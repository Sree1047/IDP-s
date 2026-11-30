"""Builds docs/Capstone_Submission.docx (justification, validation and screenshots)."""
from pathlib import Path

from docx import Document
from docx.shared import Inches, Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH

ROOT = Path(__file__).resolve().parent.parent
IMG = ROOT / "docs" / "img"
doc = Document()
doc.styles["Normal"].font.name = "Calibri"
doc.styles["Normal"].font.size = Pt(10.5)


def table(rows, header, widths=None):
    t = doc.add_table(rows=1, cols=len(header))
    t.style = "Light Grid Accent 1"
    for i, h in enumerate(header):
        t.rows[0].cells[i].text = h
        for r in t.rows[0].cells[i].paragraphs[0].runs:
            r.bold = True
    for row in rows:
        cells = t.add_row().cells
        for i, v in enumerate(row):
            cells[i].text = v
    if widths:
        for row in t.rows:
            for i, w in enumerate(widths):
                row.cells[i].width = Inches(w)
    doc.add_paragraph()


def figure(name, caption, width=6.3):
    doc.add_picture(str(IMG / name), width=Inches(width))
    doc.paragraphs[-1].alignment = WD_ALIGN_PARAGRAPH.CENTER
    p = doc.add_paragraph(caption)
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.runs[0].italic = True


def code(text):
    p = doc.add_paragraph()
    r = p.add_run(text)
    r.font.name = "Consolas"
    r.font.size = Pt(8.5)


# ---------------------------------------------------------------- title
doc.add_heading("QeT – ITA Capstone Project (B1 – S2)", 0)
doc.add_paragraph("Python / Selenium / Behave (Cucumber BDD) / Robot Framework / REST API Automation")
doc.add_paragraph("Submission document: approach, justification, validation and execution evidence")

# ---------------------------------------------------------------- 1
doc.add_heading("1. Objective and scenario", 1)
doc.add_paragraph(
    "Automate one chained end-to-end scenario across three web sites and one REST API, "
    "using a modular, data-driven, reportable framework that runs from the command line on Chrome or Edge.")
table([
    ["1", "Web", "demoqa.com/webtables – read First name and Last name of the first row"],
    ["2", "API", "GET reqres.in/api/users?page=1 and page=2 – verify the name is NOT present in either response"],
    ["3", "API", "POST reqres.in/api/users/ with that name – store and print the returned ID"],
    ["4", "Web", "demo.automationtesting.in/Frames.html – type the stored ID in the iframe text box"],
    ["5", "Web", "katalon-demo-cura – log in, book appointments for 3 facilities (future date) with "
                 "'first name, last name, ID' in the comment; validate the confirmation page; take a snapshot"],
], ["Step", "Layer", "Action"], [0.5, 0.6, 5.4])

# ---------------------------------------------------------------- 2
doc.add_heading("2. Technology choice and justification", 1)
doc.add_paragraph(
    "The project brief names Java-style tools (TestNG, Maven, Rest Assured) but its own installation guide, "
    "the skill-set line (\"Python/Selenium Framework\", \"Cucumber BDD\", \"Python API\") and the tools to install "
    "(Behave, Robot Framework, requests) are all Python. The framework is therefore built in Python with the "
    "direct equivalents below.")
table([
    ["Cucumber", "Behave (Gherkin .feature files + step definitions)", "Same Gherkin syntax; the Python BDD tool named in the brief"],
    ["TestNG runner / @DataProvider", "Behave scenario per data row; run_tests.py runs one process per Excel row", "Data-driven + parallel execution"],
    ["Maven (build wrapper)", "requirements.txt + run_tests.py (single command)", "pip is the dependency manager for Python"],
    ["Rest Assured", "requests library wrapped in ApiClient / UsersApi", "Named in the brief's API-testing section"],
    ["POJO classes", "Python dataclasses in api/models.py", "Typed payload / response objects"],
    ["Extent / Allure", "Allure report (allure-behave)", "Allowed by the brief ('either extent or allure')"],
    ["Selenium + POM", "Selenium 4, Page Object Model in web/pages", "As specified"],
    ["Robot Framework (L3)", "robot/capstone.robot + CapstoneLibrary.py", "Skill-set line asks for Selenium with Python/Robot at L3"],
], ["Brief says", "Implemented as", "Reason"], [1.6, 2.7, 2.2])

# ---------------------------------------------------------------- 3
doc.add_heading("3. Framework architecture", 1)
code(
    "config/config.ini            URLs, credentials, API params, waits, paths, date format\n"
    "data/                        facilities.xlsx, api_checks.csv, test_data.db, runtime_data.json\n"
    "utils/                       config_reader, logger, excel_reader, data_sources (CSV+SQLite), runtime_store\n"
    "api/                         models.py (POJOs), api_client.py (status check, retry), users_api.py\n"
    "web/                         driver_factory.py, base_page.py, appointment_service.py\n"
    "web/pages/                   webtables_page, frames_page, cura_pages  (Page Object Model)\n"
    "features/                    01_user_api / 02_frames / 03_appointment .feature, steps/, environment.py\n"
    "robot/                       capstone.robot, CapstoneLibrary.py\n"
    "run_tests.py                 command-line entry point (parallel appointments + Allure)\n"
    "tools/                       data generators, local reqres mock, evidence/doc builders\n")
doc.add_paragraph(
    "Layering: feature files -> step definitions -> page objects / API library -> base page / API client. "
    "Steps contain no locators and no URLs; page objects contain no assertions about business data; "
    "the web and API libraries are fully separate modules.")

# ---------------------------------------------------------------- 4
doc.add_heading("4. Requirement-to-implementation traceability", 1)
doc.add_heading("4.1 Standards", 2)
table([
    ["Validation for every action", "Every step asserts: table row non-empty; each GET status checked and name absent; POST status 201 and ID present; frame value equals ID; confirmation fields equal entered values.",
     "features/steps/*.py, web/appointment_service.py"],
    ["No hardcoded data", "URLs, credentials, query/path params, date format, timeouts, paths in config.ini; facilities in Excel; comment template in SQLite; expected status in CSV.",
     "config/config.ini, data/"],
    ["Data sources: JSON, Excel, CSV, DB – each at least once", "JSON: runtime_data.json (name+ID hand-over). Excel: facilities.xlsx. CSV: api_checks.csv. DB: SQLite test_data.db.",
     "utils/runtime_store.py, excel_reader.py, data_sources.py"],
    ["Avoid sleep; use implicit/explicit waits", "WebDriverWait + expected_conditions through BasePage; the only time.sleep is the API 429 back-off.",
     "web/base_page.py, api/api_client.py"],
    ["Comments", "Docstrings and short intent comments throughout.", "all modules"],
    ["OOP and collections", "BasePage inheritance, page-object classes, dataclass models, services; lists/dicts/sets for names and expected details.", "web/, api/"],
], ["Standard", "How it is met", "Where"], [1.6, 3.5, 1.4])
doc.add_heading("4.2 Framework specification", 2)
table([
    ["Selenium + API automation", "Selenium 4 and requests", "web/, api/"],
    ["Cucumber BDD runner, modular", "Behave features/steps; run_tests.py as the runner", "features/, run_tests.py"],
    ["Page Object Model", "WebTablesPage, FramesPage, CuraLoginPage, CuraAppointmentPage, CuraConfirmationPage", "web/pages/"],
    ["POJO payloads and response validation", "UserRequest, CreateUserResponse, UsersPage dataclasses", "api/models.py"],
    ["Query and path params from config", "[api] base_url, users_path, pages, page_param", "config/config.ini"],
    ["Separate libraries for web and API", "web/ and api/ packages share only utils/", "project layout"],
    ["Response code validated before use", "ApiClient raises on unexpected status before parsing; expected code from CSV", "api/api_client.py"],
    ["URLs and credentials in a config file", "[urls] and [credentials]; secrets can be overridden through .env", "config.ini, .env.example"],
    ["3 facilities in Excel, parameterised", "facilities.xlsx rows drive one parallel run each", "data/facilities.xlsx"],
    ["Chrome or Edge via command line", "--browser chrome|edge (Behave -D browser=...; Robot --variable BROWSER:...)", "driver_factory.py, run_tests.py"],
    ["Event-based waits, error logs", "Explicit waits; exceptions logged with context before re-raise", "base_page.py, utils/logger.py"],
    ["Screenshot on failure", "after_step hook saves PNG for failed/error steps and attaches it to Allure", "features/environment.py"],
    ["Allure report", "allure-behave results -> reports/allure-report", "run_tests.py"],
    ["3 iterations in parallel, command line", "ThreadPoolExecutor starts one behave process per Excel facility", "run_tests.py"],
], ["Requirement", "Implementation", "Where"], [2.0, 3.2, 1.3])

# ---------------------------------------------------------------- 5
doc.add_heading("5. How to run", 1)
code(
    "python -m venv venv ; venv\\Scripts\\activate\n"
    "pip install -r requirements.txt\n"
    "python run_tests.py --browser chrome          # or --browser edge ; parallel appointments + Allure report\n"
    "allure open reports\\allure-report\n"
    "robot --pythonpath . --variable BROWSER:chrome --outputdir reports\\robot robot\n")

# ---------------------------------------------------------------- 6
doc.add_heading("6. Execution evidence and validation", 1)
doc.add_paragraph(
    "Evidence below was produced on 30-Nov-2026 on Windows with Microsoft Edge (Chrome was also run "
    "successfully earlier). Note on the API: reqres.in limits anonymous callers to 40 requests per day per IP "
    "and the daily quota was exhausted by repeated test runs, so this final evidence run used the bundled local "
    "stand-in tools/mock_reqres.py (same endpoints, status codes and JSON shape) via REQRES_BASE_URL. "
    "The same code was run against the real reqres.in earlier the same day and passed. "
    "With a REQRES_API_KEY in .env, or after the quota reset, the identical command runs against the live API.")

doc.add_heading("Step 1 – Read first row of the DemoQA web table", 2)
figure("step1_webtable.png", "Figure 1: Web table; first row gives First name = Cierra, Last name = Vega")
doc.add_paragraph("Validation: the row is located with an explicit wait and both names are asserted non-empty.")

doc.add_heading("Steps 2 and 3 – GET (page 1, page 2) and POST", 2)
code(
    "INFO api - GET http://.../api/users?page=1 -> 200\n"
    "INFO api - GET http://.../api/users?page=2 -> 200\n"
    "INFO api - POST http://.../api/users/ -> 201\n"
    "Created user ID stored and printed (value saved in data/runtime_data.json)\n")
doc.add_paragraph(
    "Validation: status code checked against the CSV (1,200 / 2,200) before parsing; the first and last name "
    "are asserted absent from every user in both pages; POST must return 201 with a non-empty id, which is "
    "stored in the JSON store and printed.")

doc.add_heading("Step 4 – Enter the stored ID in the iframe", 2)
figure("step4_frames.png", "Figure 2: Stored user ID typed into the text box inside the iframe")
doc.add_paragraph("Validation: the driver switches into the iframe and the box value is asserted equal to the stored ID.")

doc.add_heading("Step 5 – CURA login and appointments (3 facilities, parallel)", 2)
figure("step5_cura_after_login.png", "Figure 3: Logged in with credentials read from config; Make Appointment page loaded", 5.8)
doc.add_paragraph(
    "Facilities (Tokyo, Hongkong, Seoul) come from facilities.xlsx; the visit date is computed as a future date "
    "and formatted from config; the comment is '<first name> <last name> <ID>'. "
    "The three scenarios ran concurrently in separate processes and browsers.")
figure("appt_Tokyo.png", "Figure 4: Confirmation – Tokyo CURA Healthcare Center", 5.8)
figure("appt_Hongkong.png", "Figure 5: Confirmation – Hongkong CURA Healthcare Center", 5.8)
figure("appt_Seoul.png", "Figure 6: Confirmation – Seoul CURA Healthcare Center", 5.8)
doc.add_paragraph(
    "Validation: facility, readmission, program, visit date and comment on the confirmation page are each "
    "compared with the values entered; then the snapshot is saved to reports/screenshots and attached to Allure.")

doc.add_heading("Test result summary", 2)
table([
    ["Behave: 01_user_api", "1 scenario", "PASS"],
    ["Behave: 02_frames", "1 scenario", "PASS"],
    ["Behave: 03_appointment (parallel x3)", "3 scenarios (1 per facility)", "PASS x3"],
    ["Robot Framework suite", "2 tests (full flow; every Excel facility)", "PASS (2/2)"],
    ["Failure demo (99_failure_demo)", "1 deliberate failure", "Fails as designed; screenshot captured"],
], ["Suite", "Scope", "Result"], [2.6, 2.6, 1.3])

doc.add_heading("Allure report (Behave)", 2)
figure("allure_overview.png", "Figure 7: Allure overview – 3 test cases, 100% pass rate", 5.8)

doc.add_heading("Robot Framework report", 2)
figure("robot_report.png", "Figure 8: Robot report – 2 tests, 2 passed", 5.8)

doc.add_heading("Failure screenshot capability", 2)
doc.add_paragraph(
    "A deliberately failing scenario (expects the frame text box to contain text it does not contain) "
    "proves that failures are logged with the exception and a screenshot is captured automatically.")
figure("failure_screenshot.png", "Figure 9: Screenshot saved automatically by the after_step hook on failure", 5.8)

# ---------------------------------------------------------------- 7
doc.add_heading("7. Engineering decisions and issues resolved", 1)
table([
    ["Web table locator", "demoqa.com was redesigned; the table is now a plain <table>.", "Locator changed to table tbody tr:first-child td."],
    ["Corporate SSL interception", "requests failed certificate verification.", "truststore.inject_into_ssl() uses the Windows certificate store."],
    ["Chrome 'Change your password' pop-up", "Chrome breach-detection dialog blocked the CURA flow.", "Disabled via driver preferences/flags in driver_factory; Robot uses the same hardened driver."],
    ["Date picker / Book click in Chrome", "Picker stayed open; native click on Book was swallowed.", "Tab to close the picker and wait for it to disappear; JS click on Book."],
    ["Failure screenshots not saved", "behave 1.3 reports raised exceptions as 'error', not 'failed'.", "Hook checks status in (failed, error); file names sanitised for Windows."],
    ["reqres.in rate limit (429)", "40 requests/day/IP.", "Retry/back-off, fail fast when quota is zero, API key via .env, local mock for offline verification."],
    ["Config date format with %", "ConfigParser interpolation error.", "interpolation=None."],
], ["Issue", "Cause", "Resolution"], [1.7, 2.4, 2.4])

# ---------------------------------------------------------------- 8
doc.add_heading("8. Conclusion", 1)
doc.add_paragraph(
    "All five scenario steps and all listed framework specifications are implemented and were executed "
    "successfully on Edge and Chrome through the command line, with validations at every action, no hard-coded "
    "test data, four data sources, event-based waits, failure screenshots, an Allure report and parallel "
    "appointment execution. A Robot Framework (L3) implementation of the same flow is included. "
    "Known limitations: the Java toolset named in the brief is replaced by its Python equivalents (Section 2), and "
    "the final evidence run used the local API stand-in because the public API's daily quota was exhausted.")

out = ROOT / "docs" / "Capstone_Submission.docx"
doc.save(out)
print(out)
