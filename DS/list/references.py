a = [1, 2]
b = a
b.append(3)
print(a, b, a is b)

c = list(a)
c.append(4)
print(a, c, a is c)

x = 10
y = x
y += 1
print(x, y)


def addItem(items):
    items.append(99)


addItem(a)
print(a, b)

first = {"item": 10, "next": None}
second = {"item": 20, "next": None}
first["next"] = second
second["item"] = 25
print(first["next"]["item"], first["next"] is second)
