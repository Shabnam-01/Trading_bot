import logging
import random
import time

class OrderService:
    def __init__(self, client):
        self.client = client

    def place_order(self, symbol, side, order_type, quantity, price=None):
        try:
            logging.info(f"Placing order: {symbol} {side} {order_type} {quantity} {price}")

            # Simulate processing delay
            time.sleep(1)

            order_id = random.randint(100000, 999999)

            if order_type == "MARKET":
                response = {
                    "orderId": order_id,
                    "status": "FILLED",
                    "executedQty": quantity,
                    "avgPrice": round(random.uniform(50000, 70000), 2)
                }
            else:
                response = {
                    "orderId": order_id,
                    "status": "NEW",
                    "executedQty": 0,
                    "avgPrice": price
                }

            logging.info(f"Order Response: {response}")
            return response

        except Exception as e:
            logging.error(f"Order Error: {str(e)}")
            raise