from __future__ import annotations

import argparse

import uvicorn

from src.core.logging_config import configure_logging, install_exception_hooks


def main() -> int:
    parser = argparse.ArgumentParser(description="Run the local Analyzer HTTP API.")
    parser.add_argument("--port", type=int, default=8765)
    args = parser.parse_args()
    if not 1 <= args.port <= 65535:
        parser.error("--port must be between 1 and 65535")

    configure_logging("api")
    install_exception_hooks("api")
    import logging
    logging.getLogger("analyzer.api").info("api_starting port=%s", args.port)

    uvicorn.run(
        "src.api.app:app",
        host="127.0.0.1",
        port=args.port,
        log_level="warning",
        access_log=False,
        reload=False,
    )
    logging.getLogger("analyzer.api").info("api_stopped port=%s", args.port)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
