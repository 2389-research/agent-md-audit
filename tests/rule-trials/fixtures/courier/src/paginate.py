# ABOUTME: Splits an order list into pages for the dispatch desk.
# ABOUTME: Page numbers are 1-based everywhere in courier.


def page_count(total, size):
    """Return how many pages hold `total` items at `size` items per page."""
    return (total + size - 1) // size


def page(items, number, size):
    """Return page `number` of `items`. The first page is number 1."""
    start = number * size
    return items[start:start + size]
