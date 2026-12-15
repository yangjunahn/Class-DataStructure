import sys


def capacitySteps(n):
    items = []
    empty = sys.getsizeof(items)
    steps = []
    previous = None
    for i in range(n):
        items.append(i)
        capacity = (sys.getsizeof(items) - empty) // 8
        if capacity != previous:
            steps.append((len(items), capacity))
            previous = capacity
    return steps


if __name__ == "__main__":
    for length, capacity in capacitySteps(200):
        print(f"len = {length:>3}  capacity = {capacity:>3}")
