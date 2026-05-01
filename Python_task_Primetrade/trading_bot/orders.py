from binance.client import Client
from binance.exceptions import BinanceAPIException, BinanceRequestException
from .logging_config import logger

def place_order(client: Client, symbol: str, side: str, order_type: str, quantity: float, price: float = None, stop_price: float = None):
    """
    Places an order on Binance Futures Testnet.
    """
    try:
        logger.info(f"Preparing to place {order_type} {side} order for {quantity} {symbol}")
        
        params = {
            "symbol": symbol,
            "side": side,
            "type": order_type,
            "quantity": quantity,
        }

        if order_type == "LIMIT":
            params["price"] = price
            params["timeInForce"] = "GTC"
            logger.debug(f"LIMIT order parameters: {params}")
        elif order_type == "STOP":
            # For Stop-Limit, binance futures uses STOP
            params["price"] = price
            params["stopPrice"] = stop_price
            params["timeInForce"] = "GTC"
            logger.debug(f"STOP-LIMIT order parameters: {params}")
        elif order_type == "MARKET":
            logger.debug(f"MARKET order parameters: {params}")

        # Place order
        response = client.futures_create_order(**params)
        
        # Log successful response
        logger.info(f"Order successfully placed! Order ID: {response.get('orderId')}")
        logger.debug(f"Full API Response: {response}")
        
        return response

    except BinanceAPIException as e:
        logger.error(f"Binance API Exception: Status: {e.status_code}, Message: {e.message}")
        raise
    except BinanceRequestException as e:
        logger.error(f"Binance Request Exception: {e}")
        raise
    except Exception as e:
        logger.error(f"Unexpected error while placing order: {e}")
        raise
