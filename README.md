Super Simple Stocks
===================

This project implements the assignment "Super Simple Stocks" (object-oriented Python).
It supports:
 - Dividend Yield (Common / Preferred)
 - P/E Ratio
 - Recording Trades with timestamp, quantity, buy/sell, price
 - Volume Weighted Stock Price (based on trades in past 5 minutes)
 - GBCE All Share Index (geometric mean of VWSPs)

Files
-----
 - stock.py             : Trade dataclass and Stock class
 - market.py            : StockMarket class (GBCE index)
 - main.py              : Example usage / demo
 - test_super_simple_stocks.py : Unit tests (unittest)

How to run
----------
1. Ensure Python 3.8+ (3.12 recommended).
2. Place files in a single directory.

Run the demo:
    python main.py (windows) / python3 main.py (macOS)

Run unit tests:
    python -m unittest test_super_simple_stocks.py (windows) / python3 -m unittest test_super_simple_stocks.py (macOS)

Notes
-----
 - Monetary values in this implementation are expressed as integers representing pennies.
 - The VWSP calculation looks at trades in the last 5 minutes from current UTC time.
 - P/E Ratio returns `None` when dividend is zero (undefined).
 - GBCE All Share Index uses geometric mean over stocks that have a defined (>0) VWSP.
