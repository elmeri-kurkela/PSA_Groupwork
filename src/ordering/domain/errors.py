"""Business errors raised by the ordering domain and application."""

class OrderNotFoundError(Exception):
    """The requested order does not exist."""


class ComicUnavailableError(Exception):
    """A comic cannot be reserved because it is already unavailable."""


class ComicNotFoundError(Exception):
    """A requested comic does not exist in the catalogue."""


class DuplicateComicIdError(Exception):
    """An order request contains the same comic ID more than once."""


class EmptyOrderError(Exception):
    """An order request does not contain any comic IDs."""
