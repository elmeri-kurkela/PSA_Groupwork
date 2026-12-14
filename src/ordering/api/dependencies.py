# Dependency providers for the ordering API.
# These are declarations only: each function names the use case that a route
# needs and its type. The real objects are supplied by the composition root
# (main.py), so this file never imports the Infrastructure layer.

from ordering.application.cancel_order import CancelOrder
from ordering.application.get_order import GetOrder
from ordering.application.place_order import PlaceOrder


def get_place_order() -> PlaceOrder:
    # Provides the PlaceOrder use case for POST /api/v1/orders
    raise NotImplementedError("Wired in main.py")


def get_get_order() -> GetOrder:
    # Provides the GetOrder use case for GET /api/v1/orders/{id}
    raise NotImplementedError("Wired in main.py")


def get_cancel_order() -> CancelOrder:
    # Provides the CancelOrder use case for DELETE /api/v1/orders/{id}
    raise NotImplementedError("Wired in main.py")