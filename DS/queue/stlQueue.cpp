#include <deque>
#include <iostream>
#include <stdexcept>

template <typename T>
class Queue {
public:
    void enqueue(const T& x) { data.push_back(x); }

    T dequeue() {
        if (isEmpty()) throw std::out_of_range("queue is empty");
        T x = data.front();
        data.pop_front();
        return x;
    }

    const T& front() const {
        if (isEmpty()) throw std::out_of_range("queue is empty");
        return data.front();
    }

    bool isEmpty() const { return data.empty(); }
    void clear() { data.clear(); }

private:
    std::deque<T> data;
};

int main() {
    Queue<int> q;
    q.enqueue(10);
    q.enqueue(20);
    q.enqueue(30);
    std::cout << "dequeue: " << q.dequeue() << '\n';
    std::cout << "front: " << q.front() << '\n';
    q.clear();
    try {
        q.dequeue();
    } catch (const std::out_of_range& e) {
        std::cout << "error: " << e.what() << '\n';
    }
    return 0;
}
