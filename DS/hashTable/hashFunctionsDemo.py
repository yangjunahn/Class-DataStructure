from hashFunctions import GOLDEN, bucketCounts, divisionHash, multiplicationHash, stringHash

if __name__ == "__main__":
    keys = [25, 13, 16, 15, 7]
    print("x % 13:", {x: divisionHash(x, 13) for x in keys})
    x = 11
    print(f"x = {x}, m = 10: xA = {x * GOLDEN:.4f}, h = {multiplicationHash(x, 10)}")
    tens = [10 * i for i in range(1000)]
    for m in (100, 97):
        counts = bucketCounts(tens, divisionHash, m)
        print(f"tens, x % {m}: used {sum(1 for c in counts if c)}, max {max(counts)}")
    counts = bucketCounts(tens, multiplicationHash, 128)
    print(f"tens, multiplication m = 128: used {sum(1 for c in counts if c)}, max {max(counts)}")
    for word in ("cat", "act", "tac"):
        print(f"{word}: sum % 13 = {sum(map(ord, word)) % 13}, stringHash = {stringHash(word, 13)}")
