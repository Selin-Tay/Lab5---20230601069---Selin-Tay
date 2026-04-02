#include <iostream>
using namespace std;

double result = 0;

void alternatingSum(int n) {
    if (n == 0)
        return;

    alternatingSum(n - 1);

    if (n % 2 == 1)
        result += 1.0 / n;
    else
        result -= 1.0 / n;
}

int main() {
    int n;
    cout << "Enter n: ";
    cin >> n;

    alternatingSum(n);

    cout << "Result: " << result << endl;

    return 0;
}