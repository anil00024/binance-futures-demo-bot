import click
from bot.client import BinanceFuturesClient
from bot.orders import OrderManager
from bot.logging_config import setup_logger

setup_logger()


@click.command()
@click.option("--symbol", required=True)
@click.option("--side", required=True, type=click.Choice(["BUY", "SELL"]))
@click.option("--order_type", required=True, type=click.Choice(["MARKET", "LIMIT"]))
@click.option("--quantity", required=True, type=float)
@click.option("--price", required=False, type=float)
def main(symbol, side, order_type, quantity, price):
    client = BinanceFuturesClient().get_client()
    manager = OrderManager(client)

    result = manager.place_order(
        symbol=symbol,
        side=side,
        order_type=order_type,
        quantity=quantity,
        price=price
    )

    print(result)


if __name__ == "__main__":
    main()