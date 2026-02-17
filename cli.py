import click
from bot.client import BinanceFuturesClient
from bot.orders import execute_order
from bot.validators import (
    validate_side,
    validate_order_type,
    validate_price,
)

@click.command()
@click.option("--symbol", required=True, help="Trading pair e.g., BTCUSDT")
@click.option("--side", required=True, help="BUY or SELL")
@click.option("--order_type", required=True, help="MARKET or LIMIT")
@click.option("--price", required=False, type=float)
def main(symbol, side, order_type, price):

    try:
        side = validate_side(side.upper())
        order_type = validate_order_type(order_type.upper())
        price = validate_price(price, order_type)

        client = BinanceFuturesClient()

        # 🔥 Get Live Mark Price
        mark_price = float(
            client.client.futures_mark_price(symbol=symbol.upper())["markPrice"]
        )

        # 🔥 Auto Calculate Quantity (120 USDT safe notional)
        min_notional = 120
        quantity = round(min_notional / mark_price, 3)

        print("\n===== ORDER REQUEST =====")
        print(f"Symbol: {symbol}")
        print(f"Side: {side}")
        print(f"Type: {order_type}")
        print(f"Live Price: {mark_price}")
        print(f"Auto Quantity: {quantity}")

        if order_type == "LIMIT":
            print(f"Price: {price}")

        execute_order(
            client=client,
            symbol=symbol,
            side=side,
            order_type=order_type,
            quantity=quantity,
            price=price,
        )

    except Exception as e:
        print("Error:", str(e))

if __name__ == "__main__":
    main()
