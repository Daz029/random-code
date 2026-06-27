"""
figgie_odds.py
==============
Estimates P(suit is the 12-card suit | you hold n cards of it)
via Monte Carlo simulation.

Figgie deck: 40 cards, suits sized 12-10-10-8 (assignment random each game).
4 players each get 10 cards; 5 players each get 8 cards.

Usage
-----
    python figgie_odds.py                     # full table, 4 players
    python figgie_odds.py --n 3               # single query
    python figgie_odds.py --players 5         # 5-player game
    python figgie_odds.py --sims 5000000      # more simulations = tighter estimates
"""

import random
import argparse


def simulate(n_cards: int, num_players: int = 4, num_simulations: int = 1_000_000):
    """
    Returns (hits, trials) where:
      hits   = number of times we held exactly n_cards of a suit AND it was the 12-suit
      trials = number of times we held exactly n_cards of a suit (denominator)
    """
    hand_size = 40 // num_players
    suit_sizes = [12, 10, 10, 8]
    hits = 0
    trials = 0

    for _ in range(num_simulations):
        # Randomly assign suit sizes
        random.shuffle(suit_sizes)

        # Build and shuffle the deck (each card labeled by its suit index)
        deck = [suit for suit, size in enumerate(suit_sizes) for _ in range(size)]
        random.shuffle(deck)

        # Deal to our player and pick one suit to inspect
        hand = deck[:hand_size]
        watched_suit = random.randrange(4)

        if hand.count(watched_suit) == n_cards:
            trials += 1
            if suit_sizes[watched_suit] == 12:
                hits += 1

    return hits, trials


def main():
    parser = argparse.ArgumentParser(
        description="Monte Carlo: P(suit is the 12-suit | holding n cards of it) in Figgie"
    )
    parser.add_argument("--n",       type=int, default=None,  help="Cards of the suit in your hand")
    parser.add_argument("--players", type=int, default=4, choices=[4, 5])
    parser.add_argument("--sims",    type=int, default=1_000_000, help="Number of simulations")
    args = parser.parse_args()

    hand_size = 40 // args.players
    ns = [args.n] if args.n is not None else range(hand_size + 1)

    print(f"\nFiggie Monte Carlo  ({args.players} players | {hand_size} cards/hand | {args.sims:,} simulations)")
    print(f"{'n':>4}  {'P(12-suit)':>12}  {'P(not 12-suit)':>14}  {'trials':>10}")
    print("-" * 48)

    for n in ns:
        hits, trials = simulate(n, args.players, args.sims)
        if trials == 0:
            print(f"{n:>4}  {'impossible':>12}")
        else:
            p = hits / trials
            print(f"{n:>4}  {p:>12.4f}  {1-p:>14.4f}  {trials:>10,}")

    print()


if __name__ == "__main__":
    main()