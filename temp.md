1. مسیر Workspace: `D:\winprojects\analyzer\analyzer-pr32-test`

2. بله، هر دو فایل هنوز در همین Workspace هستند و تغییراتشان commit نشده است.

خروجی `git status --short`:

```text
 M src/api/lifecycle.py
 M src/tests/test_api_lifecycle.py
?? api-16064.log
?? diff.md
```

خروجی `git diff -- src/api/lifecycle.py src/tests/test_api_lifecycle.py`:

```diff
diff --git a/src/api/lifecycle.py b/src/api/lifecycle.py
index 3315ae6f..44ac7a01 100644
--- a/src/api/lifecycle.py
+++ b/src/api/lifecycle.py
@@ -3,6 +3,7 @@ from __future__ import annotations
 
 import logging
 import os
+import signal
 import socket
 import subprocess
 from pathlib import Path
@@ -15,6 +16,18 @@ import httpx
 
 logger = logging.getLogger("analyzer.api.lifecycle")
 
+_WINDOWS_API_BOOTSTRAP = "\n".join((
+    "import os, runpy, signal, sys",
+    "def _ignore_restored_sigint(signum, frame):",
+    "    return None",
+    "def _handle_ctrl_break(signum, frame):",
+    "    signal.raise_signal(signal.SIGINT)",
+    "signal.signal(signal.SIGINT, _ignore_restored_sigint)",
+    "signal.signal(signal.SIGBREAK, _handle_ctrl_break)",
+    "sys.argv = ['src.api.server', '--port', sys.argv[1]]",
+    "runpy.run_module('src.api.server', run_name='__main__')",
+))
+
 
 class ApiStartupError(RuntimeError):
     """Raised when the local API cannot become healthy before the deadline."""
@@ -51,9 +64,27 @@ class ManagedApiProcess:
             raise RuntimeError("API_PROCESS_ALREADY_STARTED")
         port = self._available_loopback_port()
         base_url = f"http://127.0.0.1:{port}"
-        command = self.command or (
-            sys.executable, "-m", "src.api.server", "--port", str(port),
-        )
+        child_env = None
+        if self.command is not None:
+            command = self.command
+        elif os.name == "nt":
+            python_executable = sys.executable
+            base_executable = getattr(sys, "_base_executable", None)
+            if base_executable and Path(base_executable) != Path(python_executable):
+                python_executable = base_executable
+                child_env = os.environ.copy()
+                site_packages = Path(sys.prefix) / "Lib" / "site-packages"
+                inherited_pythonpath = child_env.get("PYTHONPATH")
+                child_env["PYTHONPATH"] = os.pathsep.join(
+                    part for part in (str(site_packages), inherited_pythonpath) if part
+                )
+            command = (
+                python_executable, "-c", _WINDOWS_API_BOOTSTRAP, str(port),
+            )
+        else:
+            command = (
+                sys.executable, "-m", "src.api.server", "--port", str(port),
+            )
         creation_flags = getattr(subprocess, "CREATE_NEW_PROCESS_GROUP", 0)
         try:
             self.log_path.parent.mkdir(parents=True, exist_ok=True)
@@ -67,6 +98,7 @@ class ManagedApiProcess:
                     stdout=bootstrap_log,
                     stderr=subprocess.STDOUT,
                     creationflags=creation_flags,
+                    env=child_env,
                 )
             logger.info("api_child_started pid=%s port=%s", self.process.pid, port)
         except OSError:
@@ -102,11 +134,59 @@ class ManagedApiProcess:
         if process is None or process.poll() is not None:
             return
         logger.info("api_child_stopping pid=%s", process.pid)
-        process.terminate()
+
+        graceful_signal = (
+            signal.CTRL_BREAK_EVENT if os.name == "nt" else signal.SIGINT
+        )
+        try:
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
         try:
             process.wait(timeout=5)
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
index bf7b6819..abac4241 100644
--- a/src/tests/test_api_lifecycle.py
+++ b/src/tests/test_api_lifecycle.py
@@ -1,23 +1,108 @@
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
+def test_managed_api_process_gracefully_stops_api_and_logs_lifespan(tmp_path, monkeypatch):
+    api_logs_dir = Path(__file__).resolve().parents[2] / "logs"
+    available_loopback_port = ManagedApiProcess._available_loopback_port
+    for attempt in range(5):
+        existing_api_logs = set(api_logs_dir.glob("api-*.log"))
+        port = available_loopback_port()
+        monkeypatch.setattr(
+            ManagedApiProcess,
+            "_available_loopback_port",
+            staticmethod(lambda port=port: port),
+        )
+        bootstrap_path = tmp_path / f"api-bootstrap-{attempt}.log"
+        manager = ManagedApiProcess(
+            startup_timeout=15,
+            poll_interval=0.05,
+            log_path=bootstrap_path,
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
+        bootstrap_log = bootstrap_path.read_text(encoding="utf-8")
+        if process.returncode != 0 and "error while attempting to bind" in bootstrap_log:
+            continue
+        new_api_logs = set(api_logs_dir.glob("api-*.log")) - existing_api_logs
+        api_log_path = next(
+            (
+                path for path in new_api_logs
+                if f"api_starting port={port}" in path.read_text(encoding="utf-8")
+            ),
+            None,
+        )
+        assert api_log_path is not None, (
+            f"API child log missing for port={port}; bootstrap={bootstrap_log}"
+        )
+        api_log = api_log_path.read_text(encoding="utf-8")
+        assert process.returncode == 0, (
+            f"API child exit code={process.returncode} pid={process.pid} port={port}; "
+            f"bootstrap={bootstrap_log}; api_log={api_log}"
+        )
+        assert "api_lifespan_stopped" in api_log
+        assert "api_stopped" in api_log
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
