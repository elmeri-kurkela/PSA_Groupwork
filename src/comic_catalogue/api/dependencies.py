# Dependency providers for the comic catalogue API.

# The providers are placeholders until the Application layer and the Infrastructure layer exist.
# Each provider returns one use case. 

def get_list_comics():
    # Provide the ListComics use case for GET /api/v1/comics
    raise NotImplementedError("Wire ListComics once the application layer exists")

def get_get_comic():
    # Provide the GetComic use case for GET /api/v1/comics/{id}
    raise NotImplementedError("Wire GetComic once the application layer exists")

def get_list_genres():
    # Provide the ListGenres use case for GET /api/v1/genres
    raise NotImplementedError("Wire ListGenres once the application layer exists")

def get_list_conditions():
    # Provide the ListConditions use case for GET /api/v1/conditions
    raise NotImplementedError("Wire ListConditions once the application layer exists")