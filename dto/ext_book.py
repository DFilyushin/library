from typing import Optional

from dto.book import Book


class ExtBook(Book):
    annotation: Optional[str] = ''
