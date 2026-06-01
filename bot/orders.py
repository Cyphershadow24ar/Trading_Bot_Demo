import logging
from binance.exceptions import BinanceAPIException
from bot.logging_config import get_logger
from bot.client import BinanceTestnetClient
from bot.validators import validate_symbol, validate_side, validate_quantity, validate_price

logger = get_logger(__name__)

class OrderManager:
    def __init__(self, client: BinanceTestnetClient):
        self._client = client

    def place_market_order(self, symbol: str, side: str, quantity: float):
        try:
            symbol = validate_symbol(symbol)
            side = validate_side(side)
            quantity = validate_quantity(quantity)
            
            payload = {
                "symbol": symbol,
                "side": side,
                "type": "MARKET",
                "quantity": quantity,
            }
            logger.info(f"Outbound payload for MARKET order: {payload}")
            
            response = self._client.client.futures_create_order(**payload)
            logger.info(f"Incoming response: {response}")
            return response
            
        except BinanceAPIException as e:
            logger.error(f"BinanceAPIException: {e.message} (status: {e.status_code})")
            raise
        except Exception as e:
            logger.error(f"Execution anomaly: {str(e)}")
            raise

    def place_limit_order(self, symbol: str, side: str, quantity: float, price: float, timeInForce: str = 'GTC'):
        try:
            symbol = validate_symbol(symbol)
            side = validate_side(side)
            quantity = validate_quantity(quantity)
            price = validate_price(price)
            
            payload = {
                "symbol": symbol,
                "side": side,
                "type": "LIMIT",
                "quantity": quantity,
                "price": price,
                "timeInForce": timeInForce,
            }
            logger.info(f"Outbound payload for LIMIT order: {payload}")
            
            response = self._client.client.futures_create_order(**payload)
            logger.info(f"Incoming response: {response}")
            return response
            
        except BinanceAPIException as e:
            logger.error(f"BinanceAPIException: {e.message} (status: {e.status_code})")
            raise
        except Exception as e:
            logger.error(f"Execution anomaly: {str(e)}")
            raise
