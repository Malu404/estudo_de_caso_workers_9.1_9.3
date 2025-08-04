
#include "coordinator.h"
#include "channel.h"
#include <iostream>
#include "util.h"

extern Channel<std::vector<double>> vectorChan[n];
extern Channel<std::vector<double>> resultChan;

void Coordinator(const std::vector<std::vector<double>>& a, const std::vector<std::vector<double>>& b) {
    for (int i = 0; i < n; ++i)
        vectorChan[0].send(a[i]);

    for (int j = 0; j < n; ++j) {
        std::vector<double> col(n);
        for (int i = 0; i < n; ++i) col[i] = b[i][j];
        vectorChan[0].send(col);
    }

    std::vector<std::vector<double>> c(n, std::vector<double>(n));
    for (int i = n - 1; i >= 0; --i)
        c[i] = resultChan.receive();

    std::cout << "\nResultado (matriz C = A x B):\n";
    printMatrix(c);
}
