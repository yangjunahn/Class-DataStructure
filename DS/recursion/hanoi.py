def move(n, source, target, spare, moves):
    if n > 0:
        move(n - 1, source, spare, target, moves)
        moves.append((n, source, target))
        move(n - 1, spare, target, source, moves)
    return moves


if __name__ == "__main__":
    for disk, source, target in move(3, "a", "b", "c", []):
        print(f"disk {disk}: {source} -> {target}")
    print([len(move(n, "a", "b", "c", [])) for n in range(11)])
    print([2 ** n - 1 for n in range(11)])
