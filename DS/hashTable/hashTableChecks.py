import random

from hashChaining import ChainingHashTable
from hashOpenAddressing import DELETED, OpenAddressingHashTable, doubleStep, linearStep, quadraticStep

KEYS = [30, 17, 45, 8, 21, 61, 12, 38, 4, 43]
STEPS = {"linear": linearStep, "quadratic": quadraticStep, "double": doubleStep}


def show(table):
    return " ".join("." if x is None else "D" if x is DELETED else str(x) for x in table)


def chainingExample():
    t = ChainingHashTable(13)
    for x in KEYS[:8]:
        t.insert(x)
    for slot, chain in enumerate(t.table):
        if chain:
            print(f"{slot:2d}: {chain}")
    print(f"alpha = {t.loadFactor():.2f}")


def probingExample(name):
    t = OpenAddressingHashTable(13, STEPS[name], maxLoad=1.0)
    probes = []
    for x in KEYS:
        t.insert(x)
        probes.append(t.find(x)[1])
    print(f"{name:9s} {show(t.table)}  probes {probes} total {sum(probes)}")


def deleteExample():
    t = OpenAddressingHashTable(13, linearStep, maxLoad=1.0)
    for x in [17, 30, 43]:
        t.insert(x)
    t.delete(30)
    print("after delete 30:", show(t.table), "| search 43:", t.search(43))
    t.table[t.table.index(DELETED)] = None
    print("if None instead:", show(t.table), "| search 43:", t.search(43))


def randomChecks(rounds=200, seed=2027):
    rng = random.Random(seed)
    for _ in range(rounds):
        tables = [ChainingHashTable(rng.choice([5, 13, 31]))]
        tables += [OpenAddressingHashTable(rng.choice([5, 13, 31]), step) for step in STEPS.values()]
        reference = set()
        for _ in range(300):
            x = rng.randrange(200)
            op = rng.choice(["insert", "insert", "delete", "search"])
            expected = {"insert": x not in reference, "delete": x in reference, "search": x in reference}[op]
            for t in tables:
                assert getattr(t, op)(x) == expected
            if op == "insert":
                reference.add(x)
            if op == "delete":
                reference.discard(x)
        for t in tables:
            assert t.n == len(reference)
            assert all(t.search(x) for x in reference)
    print(f"random checks: {rounds} rounds passed")


if __name__ == "__main__":
    chainingExample()
    for name in STEPS:
        probingExample(name)
    deleteExample()
    t = OpenAddressingHashTable(5)
    for x in [3, 8, 13, 18]:
        t.insert(x)
        print(f"insert {x}: m = {t.m}, alpha = {t.loadFactor():.2f}, {show(t.table)}")
    randomChecks()
