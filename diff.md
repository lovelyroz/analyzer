diff --git a/src/api/lifecycle.py b/src/api/lifecycle.py
index 3315ae6f..4156103f 100644
--- a/src/api/lifecycle.py
+++ b/src/api/lifecycle.py
@@ -3,6 +3,7 @@ from __future__ import annotations
 import logging
 import os
+import signal
 import socket
 import subprocess
 from pathlib import Path
@@ -102,11 +103,59 @@ class ManagedApiProcess:
         if process is None or process.poll() is not None:
             return
         logger.info("api_child_stopping pid=%s", process.pid)
-        process.terminate()
+
+        graceful_signal = (
+            signal.CTRL_BREAK_EVENT if os.name == "nt" else signal.SIGINT
+        )
         try:
-            process.wait(timeout=5)
+            process.send_signal(graceful_signal)
+        except (OSError, ValueError):
+            logger.exception("api_child_graceful_signal_failed pid=%s", process.pid)
+        else:
+            try:
+                process.wait(timeout=5)
+            except subprocess.TimeoutExpired:
+                logger.warning(
+                    "api_child_graceful_shutdown_timeout pid=%s; terminating",
+                    process.pid,
+                )
+            else:
+                logger.info(
+                    "api_child_stopped pid=%s exit_code=%s",
+                    process.pid, process.returncode,
+                )
+                return
+
+        # The child may have exited while the signal failed or while the
+        # graceful wait timed out. Avoid sending another signal in that case.
+        if process.poll() is not None:
+            logger.info(
+                "api_child_stopped pid=%s exit_code=%s",
+                process.pid, process.returncode,
+            )
+            return
+
+        try:
+            process.terminate()
+        except OSError:
+            if process.poll() is None:
+                logger.exception("api_child_terminate_failed pid=%s", process.pid)
+
+        try:
+            process.wait(timeout=5)
         except subprocess.TimeoutExpired:
             logger.warning("api_child_terminate_timeout pid=%s; killing", process.pid)
-            process.kill()
-            process.wait(timeout=5)
-        logger.info("api_child_stopped pid=%s exit_code=%s", process.pid, process.returncode)
+            try:
+                process.kill()
+            except OSError:
+                if process.poll() is None:
+                    logger.exception("api_child_kill_failed pid=%s", process.pid)
+            try:
+                process.wait(timeout=5)
+            except subprocess.TimeoutExpired:
+                logger.error("api_child_kill_timeout pid=%s", process.pid)
+        if process.poll() is not None:
+            logger.info(
+                "api_child_stopped pid=%s exit_code=%s",
+                process.pid, process.returncode,
+            )


diff --git a/src/tests/test_api_lifecycle.py b/src/tests/test_api_lifecycle.py
index bf7b6819..f564dbfe 100644
--- a/src/tests/test_api_lifecycle.py
+++ b/src/tests/test_api_lifecycle.py
@@ -1,23 +1,96 @@
 from __future__ import annotations
 
+import os
+import signal
+import subprocess
 import sys
+from pathlib import Path
 
 import pytest
 
 from src.api.lifecycle import ApiStartupError, ManagedApiProcess
 
 
-def test_managed_api_process_starts_healthy_and_stops_child_process():
-    manager = ManagedApiProcess(startup_timeout=15, poll_interval=0.05)
-    base_url = manager.start()
-    process = manager.process
-    try:
-        assert base_url.startswith("http://127.0.0.1:")
-        assert process is not None and process.poll() is None
-    finally:
-        manager.stop()
+def test_managed_api_process_gracefully_stops_api_and_logs_lifespan(tmp_path):
+    api_logs_dir = Path(__file__).resolve().parents[2] / "logs"
+    for attempt in range(5):
+        existing_api_logs = set(api_logs_dir.glob("api-*.log"))
+        manager = ManagedApiProcess(
+            startup_timeout=15,
+            poll_interval=0.05,
+            log_path=tmp_path / f"api-bootstrap-{attempt}.log",
+        )
+        base_url = manager.start()
+        process = manager.process
+        try:
+            assert base_url.startswith("http://127.0.0.1:")
+            assert process is not None and process.poll() is None
+        finally:
+            manager.stop()
+        assert manager.process is None
+        assert process is not None and process.poll() is not None
+
+        # Match the port and require a log created during this attempt so a
+        # pre-existing API cannot satisfy the health check by accident.
+        port = base_url.rsplit(":", 1)[-1]
+        new_api_logs = set(api_logs_dir.glob("api-*.log")) - existing_api_logs
+        api_log_path = next(
+            (
+                path for path in new_api_logs
+                if f"api_starting port={port}" in path.read_text(encoding="utf-8")
+            ),
+            None,
+        )
+        if api_log_path is None:
+            continue
+        try:
+            assert "api_lifespan_stopped" in api_log_path.read_text(encoding="utf-8")
+        finally:
+            api_log_path.unlink(missing_ok=True)
+        return
+    pytest.fail("Managed API never started a child with its own operational log")
+
+
+def test_managed_api_process_falls_back_to_terminate_and_kill():
+    class StubbornProcess:
+        pid = 12345
+        returncode = None
+
+        def __init__(self):
+            self.signals = []
+            self.terminated = False
+            self.killed = False
+
+        def poll(self):
+            return self.returncode
+
+        def send_signal(self, received_signal):
+            self.signals.append(received_signal)
+            raise OSError("signal unavailable")
+
+        def terminate(self):
+            self.terminated = True
+
+        def kill(self):
+            self.killed = True
+            self.returncode = -9
+
+        def wait(self, timeout=None):
+            if self.killed:
+                return self.returncode
+            raise subprocess.TimeoutExpired("test-child", timeout)
+
+    process = StubbornProcess()
+    manager = ManagedApiProcess()
+    manager.process = process
+
+    manager.stop()
+
+    expected_signal = signal.CTRL_BREAK_EVENT if os.name == "nt" else signal.SIGINT
+    assert process.signals == [expected_signal]
+    assert process.terminated
+    assert process.killed
     assert manager.process is None
-    assert process is not None and process.poll() is not None
 
 
 def test_managed_api_process_reports_child_exit_and_captures_stderr(tmp_path):
