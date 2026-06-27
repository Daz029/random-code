import random
import numpy as np

# run simulations on cards:
# pick a 12 suit, then an 8 suit, then the others are 10, record goal suit
# deal, then record each person's hands, (ie: # of h, s, d, c) and the 12-suit
# derive odds that the 12 suit is something given that a player has 4 of a card, etc. 

iters = 100000

# s, c, d, h
# suits = ["S", "C", "D", "H"]

deck = [8,8,8,8,8,8,8,8,
        10,10,10,10,10,10,10,10,10,10,
        11,11,11,11,11,11,11,11,11,11,
        12,12,12,12,12,12,12,12,12,12,12,12]

print(len(deck))

# 10 rows represent the possible values of the max count. To pair with these, i want the odds that this value is 
# the 12. We will get this by construcint a list wiht two numbers: # of times this card is 12, # of times value appears

output = [[0,0] for i in range(11)]

for i in range(iters):
    # sample = random.sample(suits, 4)
    # twelve = sample[0]
    # eight = sample[1]
    # ten1 = sample[2]
    # ten2 = sample[3]

    # DEAL the generalied deck
    random.shuffle(deck)
    
    card_counts = {8: 0, 10: 0, 11:0, 12:0}

    for j in range(0,40):
        # new hand/ reset conditino
        if (j % 10 == 0 and j != 0):
            for key, value in card_counts.items():
                output[value][1] += 1
                # increment only if key is twelve
                if (key == 12):
                    output[value][0] += 1
            # reset card_couts
            card_counts = {8: 0, 10: 0, 11:0, 12:0}

        card_counts[deck[j]] += 1

for i in range(len(output)):
    if (output[i][1] != 0):
        output[i] = (i, output[i][0]/output[i][1])
    else:
        output[i] = (i, "N/A")
print(output)









    



