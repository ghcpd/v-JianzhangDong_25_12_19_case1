def tqdm(iterable, desc=None):
    # Simple passthrough progress wrapper for tests
    for x in iterable:
        yield x
