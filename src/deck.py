from itertools import product
import random
class Card:
    def __init__(self, rank, suit):
        self.rank = rank
        self.suit = suit
    def __repr__(self):
        return f"{self.rank}{self.suit}"
    def __eq__(self, other):
        return self.rank == other.rank and self.suit == other.suit
    def __hash__(self):
        return hash((self.rank, self.suit))
    
class Deck:
    RANKS = list(range(2, 15))  # 2–14 (A = 14)
    SUITS = ["H", "D", "C", "S"]
    def __init__(self, seed=None):
        self.seed = seed
        self.cards = self._create_deck()
        self.shuffle()
    def _create_deck(self):
        return [Card(r, s) for r in self.RANKS for s in self.SUITS]
    def shuffle(self):
        if self.seed is not None:
            random.seed(self.seed)
        random.shuffle(self.cards)
    def draw(self, n=1):
        if n > len(self.cards):
            raise ValueError("Not enough cards in deck")
        drawn = self.cards[:n]
        self.cards = self.cards[n:]
        return drawn
    def reset(self, shuffle=True):
        self.cards = self._create_deck()
        if shuffle:
            self.shuffle()