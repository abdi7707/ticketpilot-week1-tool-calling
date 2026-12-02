from typing import Any


ORDERS: dict[str, dict[str, str]] = {
    "A123": {"status": "Shipped", "carrier": "DHL", "tracking": "DHL123456789"},
    "B456": {"status": "Processing", "carrier": "Not assigned", "tracking": "Pending"},
    "C789": {"status": "Delivered", "carrier": "FedEx", "tracking": "FEDEX987654321"},
    "D012": {"status": "Cancelled", "carrier": "None", "tracking": "None"},
    "E345": {"status": "Out for delivery", "carrier": "UPS", "tracking": "UPS345678901"},
}

CUSTOMERS: dict[str, dict[str, str]] = {
    "maya@example.com": {"name": "Maya", "tier": "Gold", "open_tickets": "1"},
    "sam@example.com": {"name": "Sam", "tier": "Silver", "open_tickets": "0"},
}


def lookup_order_status(order_id: str) -> dict[str, Any]:
    """Look up the current shipping status of an order by its exact order ID."""
    order = ORDERS.get(order_id.strip().upper())
    if not order:
        return {"found": False, "order_id": order_id, "message": "Order not found"}
    return {"found": True, "order_id": order_id.strip().upper(), **order}


def lookup_customer(email: str) -> dict[str, Any]:
    """Look up customer details by an exact email address."""
    customer = CUSTOMERS.get(email.strip().lower())
    if not customer:
        return {"found": False, "email": email, "message": "Customer not found"}
    return {"found": True, "email": email.strip().lower(), **customer}
