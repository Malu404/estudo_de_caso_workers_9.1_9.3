
#include "worker.h"
#include "channel.h"
#include <vector>

extern Channel<std::vector<double>> vectorChan[n];
extern Channel<std::vector<double>> resultChan;

void Worker(int w) {
    std::vector<double> a_row(n), b_col(n), c_row(n, 0.0), temp(n);

    a_row = vectorChan[w].receive();
    for (int i = w + 1; i < n; ++i) {
        temp = vectorChan[w].receive();
        vectorChan[w + 1].send(temp);
    }

    for (int j = 0; j < n; ++j) {
        b_col = vectorChan[w].receive();
        if (w < n - 1)
            vectorChan[w + 1].send(b_col);
        double total = 0.0;
        for (int k = 0; k < n; ++k)
            total += a_row[k] * b_col[k];
        c_row[j] = total;
    }

    if (w < n - 1)
        vectorChan[w + 1].send(c_row);
    else
        resultChan.send(c_row);

    for (int i = 0; i < w; ++i) {
        temp = vectorChan[w].receive();
        if (w < n - 1)
            vectorChan[w + 1].send(temp);
        else
            resultChan.send(temp);
    }
}
