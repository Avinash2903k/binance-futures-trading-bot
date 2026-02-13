from bot.validators import validate_side, validate_order_type, validate_price
from bot.logging_config import setup_logger

logger = setup_logger("orders", "logs/orders.log")

def place_trade(client, symbol, side, order_type, quantity, price=None):
    # Input validation
    validate_side(side)
    validate_order_type(order_type)
    validate_price(order_type, price)

    order_data = {
        "symbol": symbol,
        "side": side,
        "type": order_type,
        "quantity": quantity
    }

    if order_type == "LIMIT":
        order_data["price"] = price
        order_data["timeInForce"] = "GTC"

    logger.info(f"Order Request: {order_data}")

    try:
        response = client.place_order(**order_data)
        logger.info(f"Order Response: {response}")
        return response
    except Exception as e:
        logger.error(f"Order Failed: {str(e)}")
        raise
