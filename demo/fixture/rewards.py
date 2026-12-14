class Wallet:
    def __init__(self):
        self.coins = 0

    def claim(self, reward_id):
        self.coins += 10
