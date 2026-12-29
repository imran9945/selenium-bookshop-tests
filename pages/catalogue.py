from dataclasses import dataclass
from decimal import Decimal

from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver

HOME = "https://books.toscrape.com/"


def money(text: str) -> Decimal:
    return Decimal(text.strip().removeprefix("£"))


@dataclass(frozen=True)
class Listing:
    """A book as the catalogue shows it."""

    title: str
    price: Decimal
    rating: str
    in_stock: bool
    url: str


class CataloguePage:
    """The home page, any later page of it, and any category page."""

    def __init__(self, driver: WebDriver):
        self.driver = driver

    def open(self, url: str = HOME) -> "CataloguePage":
        self.driver.get(url)
        return self

    @property
    def heading(self) -> str:
        return self.driver.find_element(By.CSS_SELECTOR, ".page-header h1").text

    @property
    def total(self) -> int:
        """The number of results the page claims to have."""
        return int(self.driver.find_element(By.CSS_SELECTOR, ".form-horizontal > strong").text)

    @property
    def position(self) -> str | None:
        found = self.driver.find_elements(By.CSS_SELECTOR, ".pager .current")
        return found[0].text if found else None

    def books(self) -> list[Listing]:
        listings = []
        for card in self.driver.find_elements(By.CSS_SELECTOR, "article.product_pod"):
            link = card.find_element(By.CSS_SELECTOR, "h3 a")
            rating = card.find_element(By.CSS_SELECTOR, ".star-rating").get_attribute("class").split()[-1]
            listings.append(
                Listing(
                    title=link.get_attribute("title"),
                    price=money(card.find_element(By.CSS_SELECTOR, ".price_color").text),
                    rating=rating,
                    in_stock="In stock" in card.find_element(By.CSS_SELECTOR, ".availability").text,
                    url=link.get_attribute("href"),
                )
            )
        return listings

    def _follow(self, selector: str) -> bool:
        links = self.driver.find_elements(By.CSS_SELECTOR, selector)
        if links:
            links[0].click()
        return bool(links)

    def next(self) -> bool:
        """Goes to the next page. False when this is the last one."""
        return self._follow(".pager .next a")

    def previous(self) -> bool:
        return self._follow(".pager .previous a")

    def open_category(self, name: str) -> "CataloguePage":
        self.driver.find_element(By.CSS_SELECTOR, ".side_categories").find_element(By.LINK_TEXT, name).click()
        return self

    def open_book(self, title: str) -> None:
        self.driver.find_element(By.CSS_SELECTOR, f'h3 a[title="{title}"]').click()
