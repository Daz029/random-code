def reduce(intervals) -> list:
    output = []

    for interval in intervals:
        noOverlap = True

        if (len(output) == 0):
            output.append(interval)
        
        intendedInt = interval

        for existingInt in output:
            if (intendedInt == existingInt):
                noOverlap = False
                break
            existingStart, existingEnd = existingInt
            currStart, currEnd = intendedInt

            # strictly overlapping
            if (existingStart <= currStart and currEnd <= existingEnd):
                print(1)
                intendedInt = (existingStart, existingEnd)
            
            # overlapped front
            elif (existingStart <= currStart and existingEnd >= currStart and existingEnd <= currEnd):
                print(2)
                intendedInt = (existingStart, currEnd)

            # overlapped end
            elif (currStart <= existingStart and existingStart <= currEnd and currEnd <= existingEnd):
                print(3)
                intendedInt = (currStart, existingEnd)

        if (noOverlap):
            output.append(intendedInt)

    nextoutput = reduce(output)
    print(output, nextoutput)
    if (nextoutput == output):
        return nextoutput
    else:
        return reduce(output)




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

    adjusted = reduce(ranges)

    print(adjusted)

    # count amount in ranges

