from __future__ import annotations

import argparse

import uvicorn


def main() -> int:
    parser = argparse.ArgumentParser(description="Run the local Analyzer HTTP API.")
    parser.add_argument("--port", type=int, default=8765)
    args = parser.parse_args()
    if not 1 <= args.port <= 65535:
        parser.error("--port must be between 1 and 65535")

    uvicorn.run(
        "src.api.app:app",
        host="127.0.0.1",
        port=args.port,
        log_level="warning",
        access_log=False,
        reload=False,
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
