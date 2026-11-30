"""Captures step-wise screenshots (web table, frames, CURA login, reports) for the submission document."""
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from utils.runtime_store import load  # noqa: E402
from web.driver_factory import create_driver  # noqa: E402
from web.pages.frames_page import FramesPage  # noqa: E402
from web.pages.webtables_page import WebTablesPage  # noqa: E402
from web.pages.cura_pages import CuraLoginPage, CuraAppointmentPage  # noqa: E402

IMG = ROOT / "docs" / "img"
IMG.mkdir(parents=True, exist_ok=True)


def shot(driver, name):
    driver.save_screenshot(str(IMG / name))


def main(browser="edge"):
    driver = create_driver(browser)
    try:
        WebTablesPage(driver).load()
        WebTablesPage(driver).first_row_names()
        shot(driver, "step1_webtable.png")

        frames = FramesPage(driver)
        frames.load()
        frames.enter_text_in_frame(str(load().get("user_id", "")))
        shot(driver, "step4_frames.png")
        frames.leave_frame()

        CuraLoginPage(driver).login()
        CuraAppointmentPage(driver).is_loaded()
        shot(driver, "step5_cura_after_login.png")
    finally:
        driver.quit()

    # Reports are rendered from a local web server so Allure's JS loads
    server = subprocess.Popen([sys.executable, "-m", "http.server", "8765", "--directory",
                               str(ROOT / "reports" / "allure-report")],
                              stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    time.sleep(2)
    driver = create_driver(browser)
    try:
        driver.set_window_size(1400, 1000)
        driver.get("http://127.0.0.1:8765/index.html")
        time.sleep(4)
        shot(driver, "allure_overview.png")
        driver.get((ROOT / "reports" / "robot" / "report.html").as_uri())
        time.sleep(2)
        shot(driver, "robot_report.png")
    finally:
        driver.quit()
        server.terminate()


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "edge")

