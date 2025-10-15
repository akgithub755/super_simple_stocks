import unittest
from datetime import datetime, timedelta, timezone
from stock import Stock, StockType
from market import StockMarket


class TestSuperSimpleStocks(unittest.TestCase):
    def setUp(self):
        self.pop = Stock(symbol="POP", stock_type=StockType.COMMON, last_dividend=8, par_value=100)
        self.gin = Stock(symbol="GIN", stock_type=StockType.PREFERRED, last_dividend=8, fixed_dividend=0.02, par_value=100)

    def test_dividend_yield_common(self):
        self.assertAlmostEqual(self.pop.dividend_yield(100), 0.08)

    def test_dividend_yield_preferred(self):
        # fixed_dividend 2% of par_value 100 => 2
        self.assertAlmostEqual(self.gin.dividend_yield(100), 2 / 100)

    def test_dividend_yield_price_zero_raises(self):
        with self.assertRaises(ValueError):
            self.pop.dividend_yield(0)

    def test_pe_ratio_with_nonzero_dividend(self):
        self.assertAlmostEqual(self.pop.pe_ratio(100), 100 / 8)

    def test_pe_ratio_with_zero_dividend_returns_none(self):
        tea = Stock(symbol="TEA", stock_type=StockType.COMMON, last_dividend=0, par_value=100)
        self.assertIsNone(tea.pe_ratio(100))

    def test_record_trade_and_trades_list(self):
        now = datetime.now(timezone.utc)
        t = self.pop.record_trade(quantity=10, indicator="buy", price=120, timestamp=now)
        trades = self.pop.trades()
        self.assertIn(t, trades)
        self.assertEqual(trades[-1].price, 120)

    def test_vwsp_last_5_minutes(self):
        now = datetime.now(timezone.utc)
        self.pop.record_trade(quantity=100, indicator="buy", price=120, timestamp=now - timedelta(minutes=1))
        self.pop.record_trade(quantity=50, indicator="sell", price=125, timestamp=now - timedelta(minutes=2))
        # older trade outside window
        self.pop.record_trade(quantity=10, indicator="buy", price=130, timestamp=now - timedelta(minutes=10))
        vwsp = self.pop.volume_weighted_stock_price()
        expected = ((100 * 120) + (50 * 125)) / (100 + 50)
        self.assertAlmostEqual(vwsp, expected)

    def test_gbce_all_share_index(self):
        market = StockMarket()
        market.add_stock(self.pop)
        market.add_stock(self.gin)
        now = datetime.now(timezone.utc)
        self.pop.record_trade(quantity=100, indicator="buy", price=120, timestamp=now - timedelta(minutes=1))
        self.gin.record_trade(quantity=50, indicator="sell", price=200, timestamp=now - timedelta(minutes=2))
        # compute vwsp of both then geometric mean
        vwsp_pop = self.pop.volume_weighted_stock_price()
        vwsp_gin = self.gin.volume_weighted_stock_price()
        gm_expected = (vwsp_pop * vwsp_gin) ** (1 / 2)
        self.assertAlmostEqual(market.gbce_all_share_index(), gm_expected)

    def test_trade_validation(self):
        now = datetime.now(timezone.utc)
        with self.assertRaises(ValueError):
            self.pop.record_trade(quantity=0, indicator="buy", price=100, timestamp=now)
        with self.assertRaises(ValueError):
            self.pop.record_trade(quantity=10, indicator="hold", price=100, timestamp=now)
        with self.assertRaises(ValueError):
            self.pop.record_trade(quantity=10, indicator="buy", price=0, timestamp=now)


if __name__ == "__main__":
    unittest.main()
