import sys
import click
from bot.logging_config import configure_logging, get_logger
from bot.client import BinanceTestnetClient
from bot.orders import OrderManager
from bot.validators import ValidationError
from binance.exceptions import BinanceAPIException

# Initialize logging config
configure_logging()
logger = get_logger(__name__)

@click.command()
@click.option("--symbol", required=True, help="Trading pair symbol (e.g., BTCUSDT).")
@click.option("--side", required=True, type=click.Choice(['BUY', 'SELL'], case_sensitive=False), help="Order side (BUY/SELL).")
@click.option("--type", "order_type", required=True, type=click.Choice(['MARKET', 'LIMIT'], case_sensitive=False), help="Order type (MARKET/LIMIT).")
@click.option("--quantity", required=True, type=float, help="Order quantity.")
@click.option("--price", type=float, help="Limit price (required if type is LIMIT).")
def main(symbol, side, order_type, quantity, price):
    """Binance Futures Testnet Trading Bot."""
    
    order_type_upper = order_type.upper()
    side_upper = side.upper()
    
    if order_type_upper == 'LIMIT' and price is None:
        click.secho("Error: --price is required when order type is LIMIT.", fg="red")
        sys.exit(1)

    try:
        # Initialize client and manager
        client = BinanceTestnetClient()
        manager = OrderManager(client)
        
        click.secho("Sending order request to Binance Testnet...", fg="cyan")
        
        if order_type_upper == 'MARKET':
            response = manager.place_market_order(symbol, side_upper, quantity)
        else:
            response = manager.place_limit_order(symbol, side_upper, quantity, price)
            
        # Clean success summary
        click.secho("\n--- Order Success ---", fg="green", bold=True)
        click.echo(f"Order ID:     {response.get('orderId')}")
        click.echo(f"Status:       {response.get('status')}")
        click.echo(f"Executed Qty: {response.get('executedQty')}")
        click.echo(f"Avg Price:    {response.get('avgPrice')}")
        
    except ValidationError as e:
        logger.warning(f"Validation Error: {e}")
        click.secho(f"\nValidation Error: {e}", fg="red")
        sys.exit(1)
    except BinanceAPIException as e:
        logger.error(f"Binance API Error: {e.message}")
        click.secho(f"\nBinance API Error [{e.status_code}]: {e.message}", fg="red")
        sys.exit(1)
    except Exception as e:
        logger.error(f"Execution Error: {e}")
        click.secho(f"\nUnexpected Error: {e}", fg="red")
        sys.exit(1)

if __name__ == "__main__":
    main()
