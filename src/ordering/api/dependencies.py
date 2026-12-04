# Dependency providers for the ordering API.

# The providers are placeholders until the Application layer and the Infrastructure layer exist.
# Each provider returns one use case.


def get_place_order():
    # Provide the PlaceOrder use case for POST /api/v1/orders
    raise NotImplementedError("Wire PlaceOrder once the application layer exists")


def get_get_order():
    # Provide the GetOrder use case for GET /api/v1/orders/{id}
    raise NotImplementedError("Wire GetOrder once the application layer exists")


def get_cancel_order():
    # Provide the CancelOrder use case for DELETE /api/v1/orders/{id}
    raise NotImplementedError("Wire CancelOrder once the application layer exists")