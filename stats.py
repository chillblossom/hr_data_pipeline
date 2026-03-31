def average(data: list) -> float:
    """
    Calculate average of a list of integers using a for-loop. Assumes data is clean.
    """
    total = 0
    for num in data:
        total += num                        # running sum of all heart rate values
    return round(total / len(data), 2)      # mean = sum divided by how many values there are

def median(data: list) -> float:
    """
    Calculate median of a list of integers. Assumes data is clean.
    """
    sorted_data = sorted(data)              # must be in order to find the middle
    mid = len(sorted_data) // 2             # // gives us a whole number
    if len(sorted_data) % 2 == 0:          # even count means no single middle, so average the two center values
        return round((sorted_data[mid - 1] + sorted_data[mid]) / 2, 2)
    else:                                   # odd count means there is one exact middle value
        return round(sorted_data[mid], 2)

def range(data: list) -> float:
    """
    Calculate range (max - min) of a list of integers using a for-loop.
    """
    low = data[0]    # start by assuming the first value is both the smallest
    high = data[0]   # and the largest, then update as we loop
    for num in data:
        if num > high:    # found a new highest value
            high = num
        if num < low:     # found a new lowest value
            low = num
    return round(high - low, 2)     # how spread out the heart rate values are

#def rolling_avg(data: list, k: int) -> float:
    """
    CHALLENGE FUNCTION (Optional)
    """
    pass
