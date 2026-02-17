from bot.logging_config import setup_logger

logger = setup_logger()

def execute_order(client, symbol, side, order_type, quantity, price=None):
    try:
        order_params = {
            "symbol": symbol.upper(),
            "side": side,
            "type": order_type,
            "quantity": quantity,
        }

        if order_type == "LIMIT":
            order_params["price"] = price
            order_params["timeInForce"] = "GTC"

        logger.info(f"Placing Order: {order_params}")

        response = client.place_order(**order_params)

        logger.info(f"Order Response: {response}")

        print("\n===== ORDER SUCCESS =====")
        print(f"Order ID: {response.get('orderId')}")
        print(f"Status: {response.get('status')}")
        print(f"Executed Qty: {response.get('executedQty')}")
        print(f"Avg Price: {response.get('avgPrice')}")

    except Exception as e:
        logger.error(f"Order Failed: {str(e)}")
        print("\n===== ORDER FAILED =====")
        print(str(e))
