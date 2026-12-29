import math

import pytest
from selenium.webdriver.common.by import By

from pages.catalogue import HOME


def test_first_page_is_full_and_every_listing_is_complete(catalogue):
    books = catalogue.books()
    assert len(books) == 20
    for book in books:
        assert book.title
        assert book.price > 0
        assert book.rating in {"One", "Two", "Three", "Four", "Five"}


def test_page_count_matches_the_number_of_results(catalogue):
    pages = math.ceil(catalogue.total / len(catalogue.books()))
    assert catalogue.position == f"Page 1 of {pages}"


def test_next_shows_new_books_and_previous_returns_to_the_same_ones(catalogue):
    first = {book.url for book in catalogue.books()}
    assert catalogue.next()
    second = {book.url for book in catalogue.books()}
    assert not first & second
    assert catalogue.previous()
    assert {book.url for book in catalogue.books()} == first


def test_last_page_has_no_next_link(catalogue):
    last = math.ceil(catalogue.total / 20)
    catalogue.open(f"{HOME}catalogue/page-{last}.html")
    assert catalogue.position == f"Page {last} of {last}"
    assert not catalogue.next()


@pytest.mark.parametrize("name", ["Travel", "Mystery"])
def test_category_lists_as_many_books_as_it_claims(catalogue, name):
    """Travel fits on one page. Mystery needs two, so it also covers paging inside a category."""
    catalogue.open_category(name)
    assert catalogue.heading == name
    claimed, seen = catalogue.total, catalogue.books()
    while catalogue.next():
        seen += catalogue.books()
    assert len({book.url for book in seen}) == claimed


def test_missing_page_says_so(driver):
    driver.get(f"{HOME}catalogue/no-such-book/index.html")
    assert "404" in driver.find_element(By.TAG_NAME, "h1").text
