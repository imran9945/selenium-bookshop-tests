# Selenium bookshop tests

Browser tests for [Books to Scrape](https://books.toscrape.com/), a public practice shop, written with Selenium, Python and pytest.

Most of them check that the shop agrees with itself: that a book's price, rating and stock are the same everywhere, and that a page which claims 32 books really lists 32.

## What it checks

**Catalogue**
- The first page is full, and every book has a title, price and rating
- The number of pages matches the number of results
- Next shows new books, and Previous returns to the same ones
- The last page has no Next link
- A category lists as many books as it claims, across all its pages
- A missing page gives a 404 message

**Book page**
- Title, price, rating and stock match the catalogue
- Price without tax plus tax equals the price shown
- Stock is the same in both places it appears
- The breadcrumb names the right category

## Run it

You need Python 3.10 or newer and Chrome. Selenium finds the driver itself.

```
pip install -r requirements.txt
pytest
```

- `pytest --headed` shows the browser while it works
- `pytest --html=report.html --self-contained-html` writes a report, with a screenshot of any test that fails

The tests also run on every push, and the report is attached to each run under **Actions**.

## Where things are

- `pages/`: one class for each kind of page, so a change to the site is fixed in one place
- `tests/`: the tests
- `conftest.py`: starts the browser and adds screenshots to the report
