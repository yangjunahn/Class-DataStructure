#include <iostream>
#include <queue>

int main() {
    std::queue<int> q;
    q.push(10);
    q.push(20);
    q.push(30);
    std::cout << "front: " << q.front() << ", back: " << q.back() << '\n';
    q.pop();
    std::cout << "front after pop: " << q.front() << '\n';
    while (!q.empty()) q.pop();
    std::cout << (q.empty() ? "queue is empty" : "queue is not empty") << '\n';
    return 0;
}
