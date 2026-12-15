#include <iostream>
#include <stdexcept>
#include <vector>

template <typename T>
class Stack {
public:
    void push(const T& value) { data.push_back(value); }

    void pop() {
        if (isEmpty()) throw std::out_of_range("stack is empty");
        data.pop_back();
    }

    const T& top() const {
        if (isEmpty()) throw std::out_of_range("stack is empty");
        return data.back();
    }

    bool isEmpty() const { return data.empty(); }
    std::size_t size() const { return data.size(); }

private:
    std::vector<T> data;
};

int main() {
    Stack<int> s;
    s.push(10);
    s.push(20);
    s.push(30);
    std::cout << "top: " << s.top() << ", size: " << s.size() << '\n';
    s.pop();
    std::cout << "top after pop: " << s.top() << '\n';
    s.pop();
    s.pop();
    try {
        s.pop();
    } catch (const std::out_of_range& e) {
        std::cout << "error: " << e.what() << '\n';
    }
    return 0;
}
