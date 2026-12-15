import heapq
from itertools import count

queue = []
order = count()
for priority, name in [(3, "승용차"), (1, "구급차"), (3, "버스"), (2, "경찰차"), (1, "소방차")]:
    heapq.heappush(queue, (priority, next(order), name))

while queue:
    priority, _, name = heapq.heappop(queue)
    print(priority, name)

scores = [72, 95, 64, 88, 95, 51, 79]
print(heapq.nlargest(3, scores), heapq.nsmallest(2, scores))
