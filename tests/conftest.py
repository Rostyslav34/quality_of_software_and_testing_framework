import pytest
from playwright.sync_api import sync_playwright
from config.config import get_config
from utils.api_client import APIClient
from datetime import datetime
from pytest_html import extras

@pytest.fixture(scope="session")
def setup_config():
    return get_config()

@pytest.fixture(scope="function")
def browser_context(setup_config):
    with sync_playwright() as p:
        browser = p[setup_config["browser"]].launch(headless=setup_config["headless"])
        context = browser.new_context(viewport=setup_config.get("viewport"))
        yield context
        context.close()
        browser.close()

@pytest.fixture(scope="session")
def api_client(setup_config):
    return APIClient(setup_config["api_url"])

@pytest.fixture(scope="function")
def api_request_context(playwright, setup_config):
    request_context = playwright.request.new_context(base_url=setup_config["api_url"])
    yield request_context
    request_context.dispose()

def pytest_configure(config):
    config._metadata = getattr(config, '_metadata', {})
    config._metadata['Project Name'] = 'E-Commerce Playwright Framework'
    config._metadata['Testing Module'] = 'UI, API & Helpers Verification'
    config._metadata['QA Automation Engineer'] = 'Rostislav'
    config._metadata['Execution Date'] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    extra = getattr(report, 'extra', [])

    if report.when == 'call':
        extra.append(extras.url("https://www.demoblaze.com", name="Target Environment"))
        extra.append(extras.text(f"Executed at: {datetime.now().strftime('%H:%M:%S')}", name="Time Log"))
        report.extra = extra