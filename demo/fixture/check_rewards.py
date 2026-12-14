import unittest

from rewards import Wallet


class ClaimTests(unittest.TestCase):
    def test_double_click_pays_once(self):
        wallet = Wallet()
        wallet.claim("daily")
        wallet.claim("daily")
        self.assertEqual(wallet.coins, 10)

    def test_different_rewards_both_pay(self):
        wallet = Wallet()
        wallet.claim("daily")
        wallet.claim("weekly")
        self.assertEqual(wallet.coins, 20)
