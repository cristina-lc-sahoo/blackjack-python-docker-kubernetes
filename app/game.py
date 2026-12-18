
import random


class Blackjack:

    def __init__(self):
        self.deck = []
        self.player_hand = []
        self.dealer_hand = []
        self.game_over = False
        self.result = None

    def new_game(self):
        suits = ["Hearts", "Diamonds", "Clubs", "Spades"]
        ranks = [
            "2", "3", "4", "5", "6", "7", "8", "9", "10",
            "J", "Q", "K", "A"
        ]

        self.deck = [
            {"rank": rank, "suit": suit}
            for suit in suits
            for rank in ranks
        ]

        random.shuffle(self.deck)

        self.player_hand = [self.deck.pop(), self.deck.pop()]
        self.dealer_hand = [self.deck.pop(), self.deck.pop()]

        self.game_over = False
        self.result = None

        player_score = self.calculate_score(self.player_hand)
        dealer_score = self.calculate_score(self.dealer_hand)

        if player_score == 21:
            self.game_over = True

            if dealer_score == 21:
                self.result = "Push — both have Blackjack"
            else:
                self.result = "Blackjack! Player wins"

        elif dealer_score == 21:
            self.game_over = True
            self.result = "Dealer has Blackjack!"

    def calculate_score(self, hand):
        score = 0
        aces = 0

        for card in hand:
            rank = card["rank"]

            if rank in ["J", "Q", "K"]:
                score += 10
            elif rank == "A":
                score += 11
                aces += 1
            else:
                score += int(rank)

        while score > 21 and aces > 0:
            score -= 10
            aces -= 1

        return score

    def hit(self):
        if self.game_over:
            return

        self.player_hand.append(self.deck.pop())

        if self.calculate_score(self.player_hand) > 21:
            self.game_over = True
            self.result = "Player busts! Dealer wins"

    def stand(self):
        if self.game_over:
            return

        while self.calculate_score(self.dealer_hand) < 17:
            self.dealer_hand.append(self.deck.pop())

        player_score = self.calculate_score(self.player_hand)
        dealer_score = self.calculate_score(self.dealer_hand)

        self.game_over = True

        if dealer_score > 21:
            self.result = "Dealer busts! Player wins"
        elif player_score > dealer_score:
            self.result = "Player wins!"
        elif player_score < dealer_score:
            self.result = "Dealer wins!"
        else:
            self.result = "Push — it's a tie"

