"""run_all.py - small orchestration helper for DevOps Oracle.

Usage examples:
  # run tests only
  python run_all.py --test

  # run tests then start the server
  python run_all.py

  # build docker image (requires docker CLI) then run server
  python run_all.py --docker-build

This script is intentionally small and beginner-friendly. It executes the
project's tests, optionally builds the Docker image, and then (by default)
starts the FastAPI app with Uvicorn.
"""
from __future__ import annotations
import argparse
import shutil
import subprocess
import sys
import time


def run_tests() -> int:
    """Run pytest and stream output. Returns pytest exit code."""
    print("-> Running tests (pytest)...")
    try:
        res = subprocess.run([sys.executable, "-m", "pytest", "-q"], check=False)
        print(f"-> pytest exit code: {res.returncode}")
        return res.returncode
    except FileNotFoundError:
        print("pytest not found. Did you install requirements? (pip install -r requirements.txt)")
        return 2


def build_docker(image_tag: str = "myoracle:latest") -> int:
    """Build a Docker image using the local Dockerfile. Returns exit code."""
    if not shutil.which("docker"):
        print("Docker CLI not found in PATH. Skipping docker build.")
        return 1
    cmd = ["docker", "build", "-t", image_tag, "."]
    print(f"-> Building Docker image {image_tag}...")
    return subprocess.run(cmd).returncode


def serve(host: str = "0.0.0.0", port: int = 8000) -> None:
    """Start the Uvicorn server (blocks). This re-uses the installed uvicorn."""
    print(f"-> Starting server at http://{host}:{port} (CTRL+C to stop)")
    try:
        # Use python -m uvicorn so this works with the environment's uvicorn
        subprocess.run([sys.executable, "-m", "uvicorn", "app:app", "--host", host, "--port", str(port)])
    except KeyboardInterrupt:
        print("\n-> Server stopped by user")


def main() -> int:
    p = argparse.ArgumentParser(description="Run tests, build Docker, and/or serve the DevOps Oracle app")
    p.add_argument("--no-tests", action="store_true", help="Skip running pytest before starting server")
    p.add_argument("--test", action="store_true", help="Run tests only and exit")
    p.add_argument("--docker-build", action="store_true", help="Build Docker image before serving (requires docker)")
    p.add_argument("--image", default="myoracle:latest", help="Docker image tag to build/use")
    p.add_argument("--host", default="0.0.0.0", help="Host for the server")
    p.add_argument("--port", type=int, default=8000, help="Port for the server")
    args = p.parse_args()

    if args.test:
        return run_tests()

    if not args.no_tests:
        code = run_tests()
        if code != 0:
            print("-> Tests failed — aborting. Fix the failures and try again. (Logs above)")
            return code

    if args.docker_build:
        code = build_docker(args.image)
        if code != 0:
            print("-> Docker build failed or was skipped. Continuing to serve locally.")
        else:
            print(f"-> Docker image built: {args.image}")
            # small pause so the user sees the message
            time.sleep(0.8)

    # By default, start the server after tests (and optional build)
    serve(args.host, args.port)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
