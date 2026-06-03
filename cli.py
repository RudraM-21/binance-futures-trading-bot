import click

from bot.client import get_client
from bot.orders import place_order
from bot.validators import (
    validate_side,
    validate_order_type,
    validate_quantity
)

@click.command()
@click.option("--symbol", required=True)
@click.option("--side", required=True)
@click.option("--order-type", required=True)
@click.option("--quantity", type=float, required=True)
@click.option("--price", type=float)
def main(symbol, side, order_type, quantity, price):

    try:
        side = validate_side(side)
        order_type = validate_order_type(order_type)
        quantity = validate_quantity(quantity)

        if order_type == "LIMIT" and price is None:
            raise ValueError("Price is required for LIMIT orders")

        client = get_client()

        response = place_order(
            client,
            symbol,
            side,
            order_type,
            quantity,
            price
        )

        print("Order ID:", response.get("orderId"))
        print("Status:", response.get("status"))
        print("Executed Qty:", response.get("executedQty"))
        print("Avg Price:", response.get("avgPrice"))

    except Exception as e:
        print("Failed:", e)

if __name__ == "__main__":
    main()
