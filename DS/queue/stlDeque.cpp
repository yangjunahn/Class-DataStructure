#include <deque>
#include <iostream>

int main() {
    std::deque<int> d;
    d.push_back(10);
    d.push_back(20);
    d.push_front(5);
    std::cout << "front: " << d.front() << ", back: " << d.back() << '\n';
    d.pop_front();
    d.pop_back();
    std::cout << "remaining: " << d.front() << ", size: " << d.size() << '\n';
    return 0;
}
