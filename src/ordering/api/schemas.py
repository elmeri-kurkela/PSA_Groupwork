# API schemas for ordering
from uuid import UUID
from pydantic import BaseModel, ConfigDict, Field

class PlaceOrderRequest(BaseModel):
    # Request body for POST /api/v1/orders

    # Minimum one comic is required for an order.
    # Empty list will be rejected with a 422 code.
    comic_ids: list[int] = Field(min_length=1, examples=[[1, 2, 3]])

class OrderItemResponse(BaseModel):
    # One comic that is in an order.
    model_config = ConfigDict(from_attributes=True)

    comic_id: int
    title: str

class OrderResponse(BaseModel):
    # A single order as returned by POST /api/v1/orders or GET /orders/{id}.
    model_config = ConfigDict(from_attributes=True)

    # There is no login, so the UUID will serve as an id to cancel (delete) orders.
    id: UUID
    items: list[OrderItemResponse]

class ErrorResponse(BaseModel):
    detail: str