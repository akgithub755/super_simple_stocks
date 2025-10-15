from __future__ import annotations
from math import prod
from typing import Dict, Iterable, List, Optional
from stock import Stock  # relative import if packaged; if running as files in same dir, change to `from stock import Stock`


class StockMarket:
    """
    Represents the market containing stocks and provides market-level metrics.
    """

    def __init__(self) -> None:
        self._stocks: Dict[str, Stock] = {}

    def add_stock(self, stock: Stock) -> None:
        if stock.symbol in self._stocks:
            raise ValueError(f"Stock with symbol '{stock.symbol}' already exists in market")
        self._stocks[stock.symbol] = stock

    def get_stock(self, symbol: str) -> Optional[Stock]:
        return self._stocks.get(symbol)

    def all_stocks(self) -> List[Stock]:
        return list(self._stocks.values())

    def gbce_all_share_index(self) -> Optional[float]:
        """
        Calculate GBCE All Share Index as geometric mean of Volume Weighted Stock Prices
        for all stocks in the market.

        - Only includes stocks that have a defined (non-None, >0) VWSP.
        - Returns None if there are no valid VWSPs to compute the geometric mean.
        """
        vwsp_list = []
        for s in self._stocks.values():
            vwsp = s.volume_weighted_stock_price()
            if vwsp is not None and vwsp > 0:
                vwsp_list.append(vwsp)

        if not vwsp_list:
            return None

        # geometric mean: (p1 * p2 * ... * pn) ** (1/n)
        # use math.prod if available (we imported prod)
        product = 1.0
        for val in vwsp_list:
            product *= val

        gm = product ** (1.0 / len(vwsp_list))
        return gm
