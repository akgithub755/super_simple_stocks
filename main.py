from datetime import datetime, timedelta, timezone
from stock import Stock, StockType
from market import StockMarket

def pennies(amount_dollars: float) -> int:
    """
    Helper to convert dollars (or units) to pennies as int.
    For this assignment we treat provided sample values as pennies directly,
    but you may use this helper if you want to work in dollars.
    """
    return int(round(amount_dollars * 100))

def demo():
    # Create stocks from sample Table 1 (values are already in pennies)
    tea = Stock(symbol="TEA", stock_type=StockType.COMMON, last_dividend=0, par_value=100)
    pop = Stock(symbol="POP", stock_type=StockType.COMMON, last_dividend=8, par_value=100)
    ale = Stock(symbol="ALE", stock_type=StockType.COMMON, last_dividend=23, par_value=60)
    gin = Stock(symbol="GIN", stock_type=StockType.PREFERRED, last_dividend=8, fixed_dividend=0.02, par_value=100)
    joe = Stock(symbol="JOE", stock_type=StockType.COMMON, last_dividend=13, par_value=250)

    market = StockMarket()
    for s in (tea, pop, ale, gin, joe):
        market.add_stock(s)

    # Record some trades: some within last 5 minutes and some older than 5 minutes
    now = datetime.now(timezone.utc)
    # trades for POP
    pop.record_trade(quantity=100, indicator="buy", price=120, timestamp=now - timedelta(minutes=1))
    pop.record_trade(quantity=50, indicator="sell", price=125, timestamp=now - timedelta(minutes=2))
    pop.record_trade(quantity=10, indicator="buy", price=130, timestamp=now - timedelta(minutes=10))  # older

    # trades for GIN
    gin.record_trade(quantity=80, indicator="buy", price=200, timestamp=now - timedelta(minutes=3))
    gin.record_trade(quantity=20, indicator="sell", price=195, timestamp=now - timedelta(minutes=1))

    # trades for JOE
    joe.record_trade(quantity=5, indicator="buy", price=250, timestamp=now - timedelta(minutes=4))

    # Compute some values
    print(f"Dividend Yield for POP at price 120: {pop.dividend_yield(120):.2%}")
    print(f"P/E Ratio for POP at price 120: {pop.pe_ratio(120)}" )
    print(f"VWSP for POP (last 5 min): {pop.volume_weighted_stock_price():.2f}")
    print(f"VWSP for GIN (last 5 min): {gin.volume_weighted_stock_price():.2f}")
    print(f"VWSP for JOE (last 5 min): {joe.volume_weighted_stock_price():.2f}")

    print(f"GBCE All Share Index (geometric mean of VWSPs): {market.gbce_all_share_index():.2f}")

if __name__ == "__main__":
    demo()
