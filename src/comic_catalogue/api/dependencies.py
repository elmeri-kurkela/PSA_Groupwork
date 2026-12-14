# Dependency providers for the comic catalogue API.
# get_list_comics and get_get_comic are declarations only: they name the use
# case a route needs, and main.py (the composition root) supplies the real one,
# so this file never imports the Infrastructure layer.
# get_list_genres and get_list_conditions need no repository, so they are
# built here.

from comic_catalogue.application.get_comic import GetComic
from comic_catalogue.application.list_comics import ListComics
from comic_catalogue.application.list_conditions import ListConditions
from comic_catalogue.application.list_genres import ListGenres


def get_list_comics() -> ListComics:
    # Provides the ListComics use case for GET /api/v1/comics
    raise NotImplementedError("Wired in main.py")


def get_get_comic() -> GetComic:
    # Provides the GetComic use case for GET /api/v1/comics/{comic_id}
    raise NotImplementedError("Wired in main.py")


def get_list_genres() -> ListGenres:
    # Provides the ListGenres use case for GET /api/v1/genres
    return ListGenres()


def get_list_conditions() -> ListConditions:
    # Provides the ListConditions use case for GET /api/v1/conditions
    return ListConditions()