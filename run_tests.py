"""Command-line entry point.

Usage:  python run_tests.py --browser chrome|edge

1. Runs the prerequisite features (web table -> API -> frames) sequentially.
2. Runs one Behave process per Excel facility row IN PARALLEL for the appointments.
3. Allure results go to reports/allure-results (view with: allure serve reports/allure-results).
"""
import argparse
import os
import shutil
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor

from utils.config_reader import Config, ROOT
from utils.excel_reader import read_facilities


def behave_cmd(browser, targets, extra=()):
    return [sys.executable, "-m", "behave", "-f", "allure_behave.formatter:AllureFormatter",
            "-o", Config.path("allure_results"), "-f", "pretty",
            "-D", f"browser={browser}", *extra, *targets]


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--browser", default=Config.get("browser", "default"), choices=["chrome", "edge"])
    args = parser.parse_args()
    shutil.rmtree(Config.path("allure_results"), ignore_errors=True)  # fresh results every run

    pre = subprocess.run(behave_cmd(args.browser, ["features/01_user_api.feature",
                                                   "features/02_frames.feature"]))
    if pre.returncode != 0:
        print("Prerequisite features failed; skipping appointments.")
        return pre.returncode

    facilities = [f.facility for f in read_facilities()]
    with ThreadPoolExecutor(max_workers=len(facilities)) as pool:
        procs = list(pool.map(
            lambda fac: subprocess.run(behave_cmd(args.browser, ["features/03_appointment.feature"],
                                                  ["-D", f"facility={fac}"])), facilities))
    generate_report()
    return 0 if all(p.returncode == 0 for p in procs) else 1


def generate_report():
    """Build the Allure HTML report (needs the Allure CLI on PATH; skipped otherwise)."""
    allure = shutil.which("allure")
    if not allure:
        print("Allure CLI not found; run: allure generate reports/allure-results -o reports/allure-report")
        return
    subprocess.run([allure, "generate", Config.path("allure_results"), "-o",
                    os.path.join(ROOT, "reports", "allure-report"), "--clean"])
    print("Allure report: reports/allure-report/index.html (open with: allure open reports/allure-report)")


if __name__ == "__main__":
    sys.exit(main())
