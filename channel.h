
#pragma once
#include <queue>
#include <mutex>
#include <condition_variable>

template<typename T>
class Channel {
    std::queue<T> q;
    std::mutex mtx;
    std::condition_variable cv;
public:
    void send(const T& value) {
        std::unique_lock<std::mutex> lock(mtx);
        q.push(value);
        cv.notify_one();
    }
    T receive() {
        std::unique_lock<std::mutex> lock(mtx);
        cv.wait(lock, [&]{ return !q.empty(); });
        T value = q.front();
        q.pop();
        return value;
    }
};

const int n = 3;
extern Channel<std::vector<double>> vectorChan[n];
extern Channel<std::vector<double>> resultChan;
