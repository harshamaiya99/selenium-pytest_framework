import pytest
import os
from datetime import datetime
from selenium import webdriver
from selenium.webdriver.edge.service import Service
# Import the reporting library
from pytest_html import extras


# 1. THE DRIVER FIXTURE (Same as before)
@pytest.fixture(scope="function")
def driver(request):
    """
    Setup: Launches Edge.
    Teardown: Closes Edge.
    """
    print("\n[Fixture] Launching Edge Browser...")

    # Point to your local driver
    driver_path = "msedgedriver.exe"
    service = Service(executable_path=driver_path)

    driver = webdriver.Edge(service=service)
    driver.maximize_window()

    # Attach the driver to the test 'node' so the reporting hook can find it later
    request.node.driver = driver

    yield driver

    print("\n[Fixture] Closing Edge Browser...")
    driver.quit()


# 2. THE REPORTING HOOK (The Magic Part)
@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """
    This function runs after every test step.
    It checks if the test failed, and if so, takes a screenshot.
    """
    # Execute all other hooks to obtain the report object
    outcome = yield
    report = outcome.get_result()

    # We only care about the actual test execution ("call"), not setup/teardown
    if report.when == "call" and report.failed:

        # Check if the test has a 'driver' attached (from the fixture above)
        if hasattr(item, "driver"):
            driver = item.driver

            # Take screenshot as Base64 (text string) to embed directly in HTML
            # (No need to save separate .png files)
            screenshot = driver.get_screenshot_as_base64()

            # Create the HTML for the image
            html = f'<div><img src="data:image/png;base64,{screenshot}" style="width:600px;height:auto;" onclick="window.open(this.src)" align="right"/></div>'

            # Attach to the report
            extra = getattr(report, "extra", [])
            extra.append(extras.html(html))
            report.extra = extra