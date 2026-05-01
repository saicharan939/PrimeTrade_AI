import typer
from rich.console import Console
from rich.table import Table
from rich.panel import Panel

from trading_bot.client import get_binance_client
from trading_bot.validators import validate_symbol, validate_side, validate_quantity, validate_order_type_params
from trading_bot.orders import place_order
from trading_bot.logging_config import logger

app = typer.Typer(help="Binance Futures Testnet Trading Bot CLI")
console = Console()

@app.command()
def trade(
    symbol: str = typer.Option(..., "--symbol", "-s", help="Trading symbol (e.g., BTCUSDT)"),
    side: str = typer.Option(..., "--side", help="Order side: BUY or SELL"),
    order_type: str = typer.Option(..., "--type", "-t", help="Order type: MARKET, LIMIT, STOP (Stop-Limit)"),
    quantity: float = typer.Option(..., "--quantity", "-q", help="Quantity to trade"),
    price: float = typer.Option(None, "--price", "-p", help="Price for LIMIT or STOP orders"),
    stop_price: float = typer.Option(None, "--stop-price", help="Stop price for STOP orders"),
):
    """
    Place an order on Binance Futures Testnet.
    """
    try:
        # 1. Validation
        symbol = validate_symbol(symbol)
        side = validate_side(side)
        validate_quantity(quantity)
        
        order_type = order_type.upper()
        if order_type == "STOP_LIMIT":
            order_type = "STOP" # map to Binance Futures enum
            
        validate_order_type_params(order_type, price, stop_price)

        # Print Request Summary
        console.print(Panel(
            f"[bold cyan]Order Request Summary[/bold cyan]\n"
            f"Symbol:   [yellow]{symbol}[/yellow]\n"
            f"Side:     [green if side=='BUY' else red]{side}[/]\n"
            f"Type:     [magenta]{order_type}[/magenta]\n"
            f"Quantity: {quantity}\n"
            f"Price:    {price if price else 'N/A'}\n"
            f"Stop Px:  {stop_price if stop_price else 'N/A'}",
            title="Binance Futures Testnet", expand=False
        ))

        # 2. Get Client
        with console.status("[bold green]Connecting to Testnet...[/bold green]"):
            client = get_binance_client()

        # 3. Place Order
        with console.status("[bold green]Placing order...[/bold green]"):
            response = place_order(
                client=client,
                symbol=symbol,
                side=side,
                order_type=order_type,
                quantity=quantity,
                price=price,
                stop_price=stop_price
            )

        # 4. Success Output
        table = Table(title="[bold green]Order Placed Successfully![/bold green]")
        table.add_column("Order ID", style="cyan")
        table.add_column("Status", style="magenta")
        table.add_column("Executed Qty", style="green")
        table.add_column("Avg Price", style="yellow")

        table.add_row(
            str(response.get("orderId")),
            response.get("status"),
            response.get("executedQty", "0"),
            response.get("avgPrice", "0")
        )
        
        console.print(table)
        console.print("[bold green]Check bot.log for full details.[/bold green]")

    except ValueError as ve:
        console.print(f"[bold red]Validation Error:[/bold red] {ve}")
        logger.error(f"Validation Error: {ve}")
    except Exception as e:
        console.print(f"[bold red]Execution Error:[/bold red] Check bot.log for details.")
        logger.error(f"Execution Error: {str(e)}")

if __name__ == "__main__":
    app()
