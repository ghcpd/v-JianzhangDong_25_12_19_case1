def mean(arr):
    a = list(arr)
    return sum(a) / len(a) if len(a) else 0.0

def std(arr):
    a = list(arr)
    mu = mean(a)
    var = sum((x - mu) ** 2 for x in a) / (len(a) - 0 if len(a) else 1)
    return var ** 0.5
