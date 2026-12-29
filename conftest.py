import pytest
from selenium import webdriver

from pages.book import BookPage
from pages.catalogue import CataloguePage


def pytest_addoption(parser):
    parser.addoption("--headed", action="store_true", help="show the browser while the tests run")


@pytest.fixture(scope="session")
def driver(request):
    options = webdriver.ChromeOptions()
    options.add_argument("--window-size=1280,900")
    if not request.config.getoption("--headed"):
        options.add_argument("--headless=new")
    driver = webdriver.Chrome(options=options)
    driver.set_page_load_timeout(30)
    yield driver
    driver.quit()


@pytest.fixture
def catalogue(driver):
    return CataloguePage(driver).open()


@pytest.fixture
def book(driver):
    return BookPage(driver)


@pytest.hookimpl(wrapper=True)
def pytest_runtest_makereport(item, call):
    """Puts a screenshot in the HTML report when a test fails."""
    report = yield
    driver = getattr(item, "funcargs", {}).get("driver")
    html = item.config.pluginmanager.getplugin("html")
    if report.when == "call" and report.failed and driver and html:
        from pytest_html import extras

        report.extras = [*getattr(report, "extras", []), extras.png(driver.get_screenshot_as_base64())]
    return report
