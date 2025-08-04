#include "channel.h"
#include "coordinator.h"
#include <iostream>
#include <vector>
#include <thread>

#include "worker.h"
#include "util.h"

using namespace std;

int main() {
    auto A = generateMatrixA();
    auto B = generateMatrixB();

    cout << "Matriz A:\n";
    printMatrix(A);

    cout << "\nMatriz B:\n";
    printMatrix(B);

    vector<thread> threads;
    for (int i = 0; i < n; ++i)
        threads.emplace_back(Worker, i);

    Coordinator(A, B);

    for (auto& t : threads) t.join();

    return 0;
}
