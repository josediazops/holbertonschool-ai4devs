def last_n_items(items, n):
    """Return the last n items of a list."""
    result = []
    start = len(items) - n
    for i in range(start, len(items)):
        result.append(items[i])
    return result


if __name__ == "__main__":
    data = [1, 2, 3, 4, 5]
    print(last_n_items(data, 2))
    print(last_n_items(data, 5))
    assert last_n_items(data, 3) == [3, 4, 5]
    assert last_n_items(data, 2) == [4, 5]
    assert last_n_items(data, 5) == [1, 2, 3, 4, 5]
    print("All tests passed")
