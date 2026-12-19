"""Local dev launcher – fixes Windows event loop for psycopg3 async.

Usage:  uv run python run.py [--reload]
"""
import argparse
import asyncio
import sys

if sys.platform == "win32":
    asyncio.set_event_loop_policy(asyncio.WindowsSelectorEventLoopPolicy())

import uvicorn  # noqa: E402

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--reload", action="store_true", help="Enable auto-reload")
    args = parser.parse_args()

    if args.reload:
        # reload spawns subprocess; rely on main.py's inline policy fix
        uvicorn.run("app.main:app", host="0.0.0.0", port=18080, reload=True)
    else:
        from app.main import app  # import AFTER policy is set

        uvicorn.run(app, host="0.0.0.0", port=18080, loop=asyncio.SelectorEventLoop)
