from datetime import datetime, timezone
from uuid import uuid4

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field


app = FastAPI(title="RetailX Application API")

# Temporary in-memory storage for this local application simulation.
# Data will reset if the API server is restarted.
orders = {}
events = []


class Order(BaseModel):
    customer_id: int = Field(gt=0)
    product_id: int = Field(gt=0)
    quantity: int = Field(gt=0)
    price: float = Field(gt=0)


class OrderStatusUpdate(BaseModel):
    status: str


def record_event(order_record: dict, event_type: str) -> dict:
    """Create and store an event whenever an order is created or updated."""
    event = {
        "event_id": str(uuid4()),
        "order_id": order_record["order_id"],
        "customer_id": order_record["customer_id"],
        "product_id": order_record["product_id"],
        "quantity": order_record["quantity"],
        "price": order_record["price"],
        "total_amount": order_record["total_amount"],
        "order_status": order_record["order_status"],
        "payment_status": order_record["payment_status"],
        "event_type": event_type,
        "event_timestamp": datetime.now(timezone.utc).isoformat(),
    }
    events.append(event)
    return event


@app.get("/")
def home():
    return {
        "application": "RetailX",
        "status": "running",
    }


@app.post("/orders")
def create_order(order: Order):
    order_id = "ORD-" + str(uuid4())[:8]

    new_order = {
        "order_id": order_id,
        "customer_id": order.customer_id,
        "product_id": order.product_id,
        "quantity": order.quantity,
        "price": order.price,
        "total_amount": order.quantity * order.price,
        "order_status": "Created",
        "payment_status": "Pending",
    }

    orders[order_id] = new_order
    event = record_event(new_order, "order_created")

    return event


@app.get("/orders")
def get_orders():
    return list(orders.values())


@app.get("/orders/{order_id}")
def get_order(order_id: str):
    if order_id not in orders:
        raise HTTPException(status_code=404, detail="Order not found")

    return orders[order_id]


@app.patch("/orders/{order_id}/status")
def update_order_status(order_id: str, update: OrderStatusUpdate):
    if order_id not in orders:
        raise HTTPException(status_code=404, detail="Order not found")

    orders[order_id]["order_status"] = update.status
    event = record_event(orders[order_id], "order_status_updated")

    return event


@app.get("/events")
def get_events(after: int = 0):
    """Return events after a simple numeric cursor for incremental polling."""
    if after < 0:
        raise HTTPException(status_code=400, detail="'after' must be zero or greater")

    return {
        "events": events[after:],
        "next_cursor": len(events),
    }
