import os
import logging
from binance.client import Client
from dotenv import load_dotenv

from bot.logging_config import get_logger

logger = get_logger(__name__)

class BinanceTestnetClient:
    def __init__(self):
        load_dotenv()
        api_key = os.getenv("BINANCE_API_KEY")
        api_secret = os.getenv("BINANCE_API_SECRET")
        
        if not api_key or not api_secret:
            raise ValueError("BINANCE_API_KEY and BINANCE_API_SECRET must be set in .env")
            
        self.client = Client(api_key, api_secret)
        # Point to the active demo testnet
        self.client.FUTURES_URL = "https://demo-fapi.binance.com/fapi"
        logger.info("BinanceTestnetClient initialized with active demo endpoint (https://demo-fapi.binance.com).")
