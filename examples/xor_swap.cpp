#include <iostream>
#include <cassert>

int main() {
    unsigned int a = 10;
    unsigned int b = 20;

    const unsigned int original_a = a;
    const unsigned int original_b = b;

    std::cout << "Initial: "
              << a << ", " << b << '\n';

    b ^= a;

    std::cout << "Step 1: "
              << a << ", " << b << '\n';

    a ^= b;

    std::cout << "Step 2: "
              << a << ", " << b << '\n';

    b ^= a;

    std::cout << "Step 3: "
              << a << ", " << b << '\n';

    assert(a == original_b);
    assert(b == original_a);

    std::cout << "PASS: Classical XOR swap\n";

    return 0;
}
