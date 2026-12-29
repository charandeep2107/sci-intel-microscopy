#!/usr/bin/env python3
"""Start the local SciData backend and React development server together."""

import os
from pathlib import Path
import shutil
import signal
import socket
import subprocess
import sys
import time
from urllib.request import urlopen

ROOT = Path(__file__).resolve().parent
FRONTEND = ROOT / "project" / "frontend"
WINDOWS = os.name == "nt"


def stop(process):
    if WINDOWS:
        if process.poll() is None:
            subprocess.run(["taskkill", "/PID", str(process.pid), "/T", "/F"], check=False)
    else:
        # Include the Uvicorn reloader and npm's child processes.
        try:
            os.killpg(process.pid, signal.SIGTERM)
            process.wait(timeout=5)
        except subprocess.TimeoutExpired:
            os.killpg(process.pid, signal.SIGKILL)
        except ProcessLookupError:
            pass
    process.wait()


def main():
    interpreter = "Scripts/python.exe" if WINDOWS else "bin/python"
    candidates = [ROOT / env / interpreter for env in (".venv", ".venv311")]
    python = next((str(p) for p in candidates if p.is_file()), sys.executable)
    npm = shutil.which("npm")
    if not npm or not (FRONTEND / "node_modules/react-scripts").is_dir():
        sys.exit("Install Node.js and run npm --prefix project/frontend ci first.")
    for port in (8000, 3000):
        with socket.socket() as probe:
            if probe.connect_ex(("127.0.0.1", port)) == 0:
                sys.exit(f"Port {port} is already in use. Stop the existing server first.")

    processes = []
    options = ({"creationflags": subprocess.CREATE_NEW_PROCESS_GROUP} if WINDOWS
               else {"start_new_session": True})
    try:
        processes.append(subprocess.Popen(
            [python, "scripts/run_backend.py"], cwd=ROOT, **options))
        processes.append(subprocess.Popen(
            [npm, "start"], cwd=FRONTEND, env={**os.environ, "PORT": "3000"}, **options))
        pending = ["http://127.0.0.1:8000/api/v1/readiness", "http://127.0.0.1:3000/"]
        deadline = time.monotonic() + 120
        while True:
            for name, process in zip(("Backend", "Frontend"), processes):
                if process.poll() is not None:
                    sys.exit(f"{name} exited with code {process.returncode}.")
            if pending:
                if time.monotonic() > deadline:
                    sys.exit(f"Startup timed out waiting for {pending[0]}")
                try:
                    with urlopen(pending[0], timeout=1):
                        pending.pop(0)
                except OSError:
                    pass
                if not pending:
                    print("\nApp ready at http://127.0.0.1:3000\n"
                          "API docs at http://127.0.0.1:8000/docs\n"
                          "Press Ctrl+C to stop both servers.", flush=True)
            time.sleep(0.5)
    except KeyboardInterrupt:
        print("\nStopping both servers...")
    finally:
        for process in reversed(processes):
            stop(process)


if __name__ == "__main__":
    signal.signal(signal.SIGTERM, signal.default_int_handler)
    main()
