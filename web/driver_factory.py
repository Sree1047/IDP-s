"""Creates Chrome / Edge drivers depending on the browser parameter."""
from selenium import webdriver

from utils.config_reader import Config

SUPPORTED = ("chrome", "edge")


def _harden(opts, headless):
    """Common options; disables the password manager / breach popup that blocks clicks on CURA."""
    if headless:
        opts.add_argument("--headless=new")
    opts.add_argument("--window-size=1920,1080")
    opts.add_argument("--disable-notifications")
    opts.add_argument("--disable-features=PasswordLeakDetection,PasswordManagerOnboarding,SafetyCheck")
    opts.add_experimental_option("excludeSwitches", ["enable-automation"])
    opts.add_experimental_option("prefs", {
        "credentials_enable_service": False,
        "profile.password_manager_enabled": False,
        "profile.password_manager_leak_detection": False,
        "password_manager_leak_detection": False,
    })
    return opts


def create_driver(browser=None):
    browser = (browser or Config.get("browser", "default")).lower()
    if browser not in SUPPORTED:
        raise ValueError(f"Unsupported browser '{browser}'. Use one of {SUPPORTED}")
    headless = Config.get_bool("browser", "headless")
    if browser == "chrome":
        driver = webdriver.Chrome(options=_harden(webdriver.ChromeOptions(), headless))
    else:
        driver = webdriver.Edge(options=_harden(webdriver.EdgeOptions(), headless))
    driver.maximize_window()
    return driver


def get_driver(context):
    """Lazily create one browser per scenario, using the -D browser=... parameter."""
    if context.driver is None:
        context.driver = create_driver(context.browser)
    return context.driver
