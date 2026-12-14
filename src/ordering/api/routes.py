# HTTP routes for ordering.
# Each route calls exactly one use case. Error status codes come from
# error_handlers.py, not from this file. 

from uuid import UUID
from fastapi import APIRouter, Depends, Response, status
from ordering.api.dependencies import get_cancel_order, get_get_order, get_place_order
from ordering.api.schemas import OrderResponse, PlaceOrderRequest, ErrorResponse

# The /api/v1 prefix is added in main.py, so paths here start at /orders.
router = APIRouter(tags=["ordering"])

@router.post(
    "/orders",
    response_model=OrderResponse,
    status_code=status.HTTP_201_CREATED,
    responses={
        404: {"model": ErrorResponse, "description": "A comic does not exist"},
        409: {"model": ErrorResponse,"description": "A comic is no longer available"},
        422: {"description":"Empty order or duplicate comic id"},
    },
)

def place_order(
    body: PlaceOrderRequest,
    response: Response,
    use_case=Depends(get_place_order),
):
    # Place an order for at least one comic.
    # Invalid or duplicate comic IDs return 422; missing comics return 404,
    # and comics that are no longer available return 409.
    order = use_case.execute(body.comic_ids)
    # Client is told where to find the new order
    response.headers["Location"] = f"/api/v1/orders/{order.id}"
    return order

@router.get(
    "/orders/{order_id}",
    response_model=OrderResponse,
    responses={404: {"model": ErrorResponse, "description": "Order not found"}},
)
def get_order(
    order_id: UUID,
    use_case=Depends(get_get_order)
):
    # Get an order and the comics in it.
    # A malformed UUID returns 422 automatically.
    # An unknown order raises OrderNotFoundError (404).
    return use_case.execute(order_id)

@router.delete(
    "/orders/{order_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    responses={404: {"model": ErrorResponse, "description": "Order not found"}}
)

def cancel_order(
    order_id: UUID,
    use_case=Depends(get_cancel_order)
):
    # Cancel an order and make its comics available again.
    # When there is no body, returns 204. 
    # An unknown order raises OrderNotFoundError (404).
    use_case.execute(order_id)
