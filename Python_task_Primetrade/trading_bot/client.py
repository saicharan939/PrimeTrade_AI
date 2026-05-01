import os
from binance.client import Client
from dotenv import load_dotenv
from .logging_config import logger

def get_binance_client() -> Client:
    """
    Initializes and returns the Binance Client for Futures Testnet.
    """
    load_dotenv()
    api_key = os.getenv("BINANCE_API_KEY")
    api_secret = os.getenv("BINANCE_API_SECRET")

    if not api_key or not api_secret:
        logger.error("API Key or Secret missing. Please set BINANCE_API_KEY and BINANCE_API_SECRET in your .env file.")
        raise ValueError("BINANCE_API_KEY and BINANCE_API_SECRET must be set in .env")

    logger.info("Initializing Binance Client for Testnet...")
    try:
        # For Binance Futures testnet, we pass testnet=True. 
        # Note: python-binance uses the spot testnet URL by default for testnet=True,
        # but the futures endpoints will route correctly if using futures_create_order.
        # Alternatively, we can set the futures API URL directly.
        client = Client(api_key, api_secret, testnet=True)
        # Verify connectivity by checking futures testnet ping
        client.futures_ping()
        logger.info("Successfully connected to Binance Futures Testnet.")
        return client
    except Exception as e:
        logger.error(f"Failed to connect to Binance Client: {str(e)}")
        raise
