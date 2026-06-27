# rwb sorting 

def colorSort(arr):
    len = len(arr)

    # 0 = red, 1 = w, 2 = b

    pos = 0

    # loop throguh and shift reds to the position, every time red gets swapped, add 1 to pos

    for i in range(pos, len):
        if (arr[i] == 0):
            swap(i, pos)
            pos += 1
    # ^do for white from pos
    
    for i in range(pos, len):
        if (arr[i] == 1):
            swap(i, pos)
            pos += 1

    return arr