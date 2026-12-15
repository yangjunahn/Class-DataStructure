#include <iostream>
#include <stack>

int main() {
    std::stack<int> s;
    s.push(10);
    s.push(20);
    s.push(30);
    std::cout << "top: " << s.top() << ", size: " << s.size() << '\n';
    s.pop();
    std::cout << "top after pop: " << s.top() << '\n';
    std::cout << (s.empty() ? "stack is empty" : "stack is not empty") << '\n';
    return 0;
}
