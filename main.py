"""
GridShield — entry point (CustomTkinter SOC UI).

Run from the project directory:
    python main.py

Skip login (development / screenshots):
    python main.py --dev
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main() -> None:
    parser = argparse.ArgumentParser(description="GridShield cyber-resilience console")
    parser.add_argument(
        "--dev",
        action="store_true",
        help="Open dashboard without login (dev / screenshots only)",
    )
    args = parser.parse_args()

    if args.dev:
        from dashboard.ctk_app import run_ctk_dev

        run_ctk_dev()
    else:
        from dashboard.shell import run_application

        run_application()


if __name__ == "__main__":
    main()
