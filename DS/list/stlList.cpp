#include <iostream>
#include <iterator>
#include <list>

void print(const char* label, const std::list<int>& items) {
    std::cout << label;
    for (int x : items) std::cout << ' ' << x;
    std::cout << " (size " << items.size() << ")\n";
}

int main() {
    std::list<int> items;
    items.push_back(10);
    items.push_back(20);
    items.push_front(5);
    print("after push:", items);
    auto it = std::next(items.begin(), 1);
    items.insert(it, 15);
    print("after insert:", items);
    items.remove(20);
    print("after remove:", items);
    items.pop_front();
    items.pop_back();
    print("after pop:", items);
    std::cout << (items.empty() ? "empty" : "not empty") << '\n';
    return 0;
}
