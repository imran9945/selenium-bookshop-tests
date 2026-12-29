"""Checks that a book's page agrees with the catalogue, and with itself."""

import pytest

from pages.catalogue import money


@pytest.mark.parametrize("place", [0, 9, 19], ids=["first", "middle", "last"])
def test_book_page_agrees_with_its_listing(catalogue, book, place):
    listing = catalogue.books()[place]
    book.open(listing.url)
    assert book.title == listing.title
    assert book.price == listing.price
    assert book.rating == listing.rating
    assert (book.stock > 0) == listing.in_stock


def test_price_without_tax_plus_tax_is_the_price_shown(catalogue, book):
    book.open(catalogue.books()[0].url)
    details = book.details
    assert money(details["Price (excl. tax)"]) + money(details["Tax"]) == money(details["Price (incl. tax)"])
    assert money(details["Price (incl. tax)"]) == book.price


def test_stock_is_the_same_in_both_places(catalogue, book):
    book.open(catalogue.books()[0].url)
    assert f"({book.stock} available)" in book.details["Availability"]


def test_breadcrumb_leads_back_to_the_books_category(catalogue, book):
    catalogue.open_category("Travel")
    listing = catalogue.books()[0]
    catalogue.open_book(listing.title)
    assert book.title == listing.title
    assert book.breadcrumb == ["Home", "Books", "Travel", listing.title]
