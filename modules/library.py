from typing import Dict, Optional


def issue_book(books: Dict[str, Optional[str]], book_id: str, student_name: str) -> bool:
    """Issue an available book to a student."""
    if book_id not in books or books[book_id] is not None:
        return False
    books[book_id] = student_name
    return True


def return_book(books: Dict[str, Optional[str]], book_id: str) -> bool:
    """Return a currently issued book to the library."""
    if book_id not in books or books[book_id] is None:
        return False
    books[book_id] = None
    return True
