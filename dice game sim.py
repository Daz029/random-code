"""
CSE 198 Week 9 - Prelecture Quiz Activity 1, Problem 4
Monte Carlo simulation of the dice game.

Game: You have a fair 10-sided die labeled 0-9. Maintain a cumulative sum S.
On each turn you choose to roll (add the die value to S, but bust to 0 on a zero)
or cash out (end the game and collect S).

Strategy: keep rolling until S >= threshold, then cash out.

Usage:
    python week9-q1.py              # prompts you for a threshold
    python week9-q1.py 100           # runs with threshold = 100
    python week9-q1.py 100 --runs 500000   # more simulations
"""

import argparse
import sys
import numpy as np


def simulate_one_game(threshold, rng):
    """Play one game with the given cutoff strategy. Returns final payout."""
    S = 0
    while S < threshold:
        roll = rng.integers(0, 10)  # uniform on {0, 1, ..., 9}
        if roll == 0:
            return 0  # busted
        S += roll
    return S  # cashed out at S >= threshold


def run(runs, threshold, seed=0):
    """Run the simulation and report bust probability and expected value."""
    rng = np.random.default_rng()
    payouts = np.array([simulate_one_game(threshold, rng) for _ in range(runs)])

    bust_prob = np.mean(payouts == 0)
    ev = np.mean(payouts)
    ev_given_survived = np.mean(payouts[payouts > 0]) if np.any(payouts > 0) else 0.0

    print(f"Strategy: roll until S >= {threshold}, then cash out")
    print(f"Simulated {runs:,} games")
    print("---")
    print(f"P(bust)             = {bust_prob:.4f}  ({bust_prob*100:.2f}%)")
    print(f"P(survive)          = {1-bust_prob:.4f}  ({(1-bust_prob)*100:.2f}%)")
    print(f"E[payout]           = ${ev:.2f}")
    print(f"E[payout | survive] = ${ev_given_survived:.2f}")

    return {
        "bust_prob": bust_prob,
        "ev": ev,
        "ev_given_survived": ev_given_survived,
    }


def get_threshold(arg):
    """Get threshold from CLI arg, or prompt the user if missing."""
    if arg is not None:
        return arg
    while True:
        raw = input("Enter your threshold (the smallest S at which you cash out): ").strip()
        try:
            t = int(raw)
            if t < 1:
                print("Threshold must be a positive integer. Try again.")
                continue
            return t
        except ValueError:
            print(f"'{raw}' isn't an integer. Try again.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Monte Carlo simulation of the dice game.")
    parser.add_argument("threshold", type=int, nargs="?", default=None,
                        help="The smallest S at which you cash out. Prompted if omitted.")
    parser.add_argument("--runs", type=int, default=100_000,
                        help="Number of simulated games (default: 100000).")
    parser.add_argument("--seed", type=int, default=0,
                        help="Random seed for reproducibility (default: 0).")
    args = parser.parse_args()

    threshold = get_threshold(args.threshold)
    run(runs=args.runs, threshold=threshold, seed=args.seed)