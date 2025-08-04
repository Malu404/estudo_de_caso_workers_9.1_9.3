
#include "util.h"

std::vector<std::vector<double>> generateMatrixA() {
    return {
        {1, 2, 0},
        {4, 5, 0},
        {7, 8, 0}
    };
}
//matriz de exemplo A
std::vector<std::vector<double>> generateMatrixB() {
    return {
        {9, 8, 7},
        {6, 5, 4},
        {3, 2, 1}
    };
}
//matriz de exemplo B
void printMatrix(const std::vector<std::vector<double>>& mat) {
    for (const auto& row : mat) {
        for (double v : row)
            std::cout << v << " ";
        std::cout << "\n";
    }
}
//printa a matriz