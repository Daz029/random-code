def numFreshIngs(ranges, ings):
    numFresh = 0
    for ing in ings:
        for interval in ranges:
            if (ing >= interval[0] and ing <= interval[1]):
                numFresh += 1
                print(ing, interval)
                break

    return numFresh

def numFreshPossible(ranges):
    allowed = []
    for interval in ranges:
        start, end = interval
        #check for overlap, adjust borders if overlapping. If not overlapping, add to allowed

        if (len(allowed) == 0):
            allowed.append(interval)
        
        noOverlap = True
        for i in range(len(allowed)):
            safestart, safeend = allowed[i]

            # larger
            if (start <= safestart and end >= safeend):
                allowed[i] = (start, end)
                noOverlap = False
                continue
            
            # oveerlap before
            if (start < safestart and end >= safestart and end <= safeend):
                allowed[i] = (start, safeend)
                noOverlap = False
                continue

            #overlap after
            if (end > safeend and start >= safestart and start <= safeend):
                allowed[i] = (safestart, end)
                noOverlap = False
                continue

        if (noOverlap):
            allowed.append(interval)

    if (allowed == ranges):
        return allowed
    else:
        return numFreshPossible(allowed)





with open("input.txt", "r") as file:
    ranges = []
    ings = []

    ing = False
    for line in file:
        if (line == "\n"):
            ing = True
            continue
        if (ing):
            ings.append(int(line.strip()))
        else:
            ranges.append(line.strip())

    for i in range(len(ranges)):
        minIdx = ranges[i].index("-")
        ranges[i] = (int(ranges[i][0:minIdx]), int(ranges[i][minIdx + 1:]))
    print(ranges)

    old = numFreshPossible(ranges)

    print(old)
    total = 0
    for interval in old:
        start, end = interval
        total += end - start + 1
        print(total)