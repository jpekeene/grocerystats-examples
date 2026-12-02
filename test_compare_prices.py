import unittest
from compare_prices import barcode_rows, compare_rows, sample_groups


class ComparisonTests(unittest.TestCase):
    def test_decimal_order_and_zeroes(self):
        rows = [{"name":"Example", "retailer":"tesco", "price_gbp":"2.50"},
                {"name":"Example", "retailer":"waitrose", "price_gbp":"1.99"}]
        self.assertEqual(compare_rows(rows)[0]["retailer"], "waitrose")
        groups = sample_groups("gtin,name,retailer,price_gbp\n00012345,Example,tesco,2.50\n")
        self.assertEqual(list(groups), ["00012345"])

    def test_unknown_or_conflicting_sizes_are_not_ranked(self):
        for status in ("unknown", "conflict", None):
            with self.assertRaises(ValueError):
                barcode_rows({"pack_size_check":status, "data":[]})

    def test_single_shop_is_permitted_but_missing_prices_are_not(self):
        row={"name":"Example", "retailer":"tesco", "price_gbp":"2.50"}
        self.assertEqual(barcode_rows({"pack_size_check":"single_shop", "data":[row]}), [row])
        with self.assertRaises(ValueError):
            compare_rows([{**row, "price_gbp":0}])


if __name__ == "__main__":
    unittest.main()
