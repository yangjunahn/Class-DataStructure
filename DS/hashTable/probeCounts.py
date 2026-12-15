import math
import random

from hashChaining import ChainingHashTable
from hashOpenAddressing import OpenAddressingHashTable, doubleStep, linearStep, quadraticStep

M = 10007
LOADS = [0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9]
STEPS = {"linear": linearStep, "quadratic": quadraticStep, "double": doubleStep}


def theory(method, alpha):
    if method == "linear":
        return (1 + 1 / (1 - alpha)) / 2, (1 + 1 / (1 - alpha) ** 2) / 2
    if method == "chaining":
        return 1 + alpha / 2, alpha
    return math.log(1 / (1 - alpha)) / alpha, 1 / (1 - alpha)


def tableFor(method):
    if method == "chaining":
        return ChainingHashTable(M)
    return OpenAddressingHashTable(M, STEPS[method], maxLoad=1.0)


def costOf(table, x):
    if isinstance(table, ChainingHashTable):
        return table.comparisons(x)
    return table.find(x)[1]


def measure(method, alpha, seed=2027, misses=5000):
    rng = random.Random(seed)
    keys = rng.sample(range(10 ** 9), int(alpha * M) + misses)
    stored, absent = keys[:int(alpha * M)], keys[int(alpha * M):]
    table = tableFor(method)
    for x in stored:
        table.insert(x)
    hit = sum(costOf(table, x) for x in stored) / len(stored)
    miss = sum(costOf(table, x) for x in absent) / len(absent)
    return hit, miss


def averaged(method, alpha, tables=5):
    runs = [measure(method, alpha, seed) for seed in range(2027, 2027 + tables)]
    return sum(hit for hit, _ in runs) / tables, sum(miss for _, miss in runs) / tables


def results():
    rows = []
    for method in ["chaining", "linear", "quadratic", "double"]:
        for alpha in LOADS:
            rows.append((method, alpha, *averaged(method, alpha), *theory(method, alpha)))
    return rows


if __name__ == "__main__":
    print("method      alpha  hit   theory  miss   theory")
    for method, alpha, hit, miss, hitTheory, missTheory in results():
        print(f"{method:10s}  {alpha:.1f}  {hit:5.2f}  {hitTheory:5.2f}  {miss:5.2f}  {missTheory:6.2f}")
