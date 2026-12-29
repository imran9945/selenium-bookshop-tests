import re
from decimal import Decimal

from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver

from pages.catalogue import money


class BookPage:
    def __init__(self, driver: WebDriver):
        self.driver = driver

    def open(self, url: str) -> "BookPage":
        self.driver.get(url)
        return self

    def _text(self, selector: str) -> str:
        return self.driver.find_element(By.CSS_SELECTOR, selector).text

    @property
    def title(self) -> str:
        return self._text(".product_main h1")

    @property
    def price(self) -> Decimal:
        return money(self._text(".product_main .price_color"))

    @property
    def rating(self) -> str:
        return self.driver.find_element(By.CSS_SELECTOR, ".product_main .star-rating").get_attribute("class").split()[-1]

    @property
    def stock(self) -> int:
        return int(re.search(r"\((\d+) available\)", self._text(".product_main .availability"))[1])

    @property
    def breadcrumb(self) -> list[str]:
        return [item.text for item in self.driver.find_elements(By.CSS_SELECTOR, ".breadcrumb li")]

    @property
    def details(self) -> dict[str, str]:
        """The product information table."""
        rows = self.driver.find_elements(By.CSS_SELECTOR, ".table-striped tr")
        return {r.find_element(By.TAG_NAME, "th").text: r.find_element(By.TAG_NAME, "td").text for r in rows}
