import random

iters = 100000

deck = [8]*8 + [10]*10 + [11]*10 + [12]*12

print(f"Deck size: {len(deck)}")

# output[n] = [hits_12, hits_10or11, hits_8, total]
output = [[0, 0, 0, 0] for _ in range(11)]

for i in range(iters):
    random.shuffle(deck)

    for player in range(4):
        hand = deck[player*10 : (player+1)*10]
        card_counts = {8: 0, 10: 0, 11: 0, 12: 0}
        for card in hand:
            card_counts[card] += 1

        for key, value in card_counts.items():
            output[value][3] += 1
            if key == 12:
                output[value][0] += 1
            elif key in (10, 11):
                output[value][1] += 1
            elif key == 8:
                output[value][2] += 1

print(f"\n{'n':>3}  {'P(12-suit)':>12}  {'P(10-suit)':>12}  {'P(8-suit)':>12}  {'trials':>8}")
print("-" * 55)
for n, (h12, h10, h8, total) in enumerate(output):
    if total == 0:
        continue
    print(f"{n:>3}  {h12/total:>12.4f}  {h10/total:>12.4f}  {h8/total:>12.4f}  {total:>8,}")