from typing import List, Dict

def calculate_average_order_value(orders: List[Dict]) -> float:
    """
    Calculates the average order value of non-cancelled orders.

    Args:
        orders: A list of dictionaries containing 'status' and 'amount'.

    Returns:
        float: The average value of valid orders. Returns 0.0 if no valid orders exist.
    """
    valid_orders = [
        order["amount"] 
        for order in orders 
        if order.get("status") != "cancelled"
    ]

    if not valid_orders:
        return 0.0

    return sum(valid_orders) / len(valid_orders)
