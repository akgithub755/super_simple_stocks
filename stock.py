from __future__ import annotations
from dataclasses import dataclass
from datetime import datetime, timedelta, timezone
from enum import Enum
from typing import List, Optional


class StockType(Enum):
    COMMON = "Common"
    PREFERRED = "Preferred"


@dataclass(frozen=True)
class Trade:
    timestamp: datetime
    quantity: int
    indicator: str  # 'buy' or 'sell'
    price: int  # price in pennies (int)

    def __post_init__(self):
        if self.quantity <= 0:
            raise ValueError("Trade quantity must be positive")
        if self.price <= 0:
            raise ValueError("Trade price must be positive")
        if self.indicator.lower() not in ("buy", "sell"):
            raise ValueError("Trade indicator must be 'buy' or 'sell'")


class Stock:
    """
    Represents a stock with basic calculations and trade recording.
    All monetary values are stored as integers representing pennies.
    """

    def __init__(
        self,
        symbol: str,
        stock_type: StockType,
        last_dividend: int,
        par_value: int,
        fixed_dividend: Optional[float] = None,
    ) -> None:
        self.symbol = symbol
        self.stock_type = stock_type
        self.last_dividend = int(last_dividend)
        self.fixed_dividend = float(fixed_dividend) if fixed_dividend is not None else None
        self.par_value = int(par_value)
        self._trades: List[Trade] = []

    def record_trade(self, quantity: int, indicator: str, price: int, timestamp: Optional[datetime] = None) -> Trade:
        """
        Record a trade for this stock.
        :param quantity: positive integer
        :param indicator: 'buy' or 'sell'
        :param price: price in pennies
        :param timestamp: optional datetime (UTC). If omitted, current UTC time is used.
        :return: Trade object recorded
        """
        ts = timestamp if timestamp is not None else datetime.now(timezone.utc)
        trade = Trade(timestamp=ts, quantity=quantity, indicator=indicator, price=price)
        self._trades.append(trade)
        return trade

    def dividend_yield(self, price: int) -> float:
        """
        Calculate dividend yield given a price (in pennies).
        Raises ValueError if price <= 0.
        """
        if price <= 0:
            raise ValueError("Price must be positive to calculate dividend yield")
        if self.stock_type == StockType.COMMON:
            # Common: last_dividend / price
            return self.last_dividend / price
        else:
            # Preferred: (fixed_dividend * par_value) / price
            if self.fixed_dividend is None:
                raise ValueError("Preferred stock must have a fixed dividend")
            return (self.fixed_dividend * self.par_value) / price

    def pe_ratio(self, price: int) -> Optional[float]:
        """
        Calculate P/E ratio: price / dividend.
        If dividend is zero, returns None to indicate undefined P/E ratio.
        """
        dividend = None
        if self.stock_type == StockType.COMMON:
            dividend = self.last_dividend
        else:
            dividend = int(self.fixed_dividend * self.par_value) if self.fixed_dividend is not None else 0

        if dividend == 0:
            return None
        return price / dividend

    def _trades_in_past_minutes(self, minutes: int = 5) -> List[Trade]:
        """
        Return trades that occurred within the past `minutes` minutes (relative to current UTC).
        """
        cutoff = datetime.now(timezone.utc) - timedelta(minutes=minutes)
        return [t for t in self._trades if t.timestamp >= cutoff]

    def volume_weighted_stock_price(self, minutes: int = 5) -> Optional[float]:
        """
        Compute the Volume Weighted Stock Price for trades in the last `minutes` minutes.
        Returns None if there are no trades in that window.
        """
        relevant = self._trades_in_past_minutes(minutes)
        if not relevant:
            return None
        total_traded_value = 0
        total_quantity = 0
        for t in relevant:
            total_traded_value += t.price * t.quantity
            total_quantity += t.quantity
        if total_quantity == 0:
            return None
        return total_traded_value / total_quantity

    def trades(self) -> List[Trade]:
        """
        Return copy of all trades recorded for this stock.
        """
        return list(self._trades)

    def __repr__(self) -> str:
        return f"<Stock {self.symbol} ({self.stock_type.value}) last_dividend={self.last_dividend} par={self.par_value}>"
