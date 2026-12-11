"""Domain errors for the comic catalogue module."""


class ComicCatalogueError(Exception):
    """Base class for all comic catalogue domain errors."""


class ComicNotFoundError(ComicCatalogueError):
    """Raised when no comic exists with the requested id."""


class InvalidComicError(ComicCatalogueError):
    """Raised when comic data breaks a domain rule."""


class ComicUnavailableError(ComicCatalogueError):
    """Raised when trying to sell a comic that is already sold."""


class ComicAlreadyAvailableError(ComicCatalogueError):
    """Raised when trying to make an already available comic available again."""