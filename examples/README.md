# Educational Examples

## XOR Swap

A classical integer XOR swap example inspired
by the explanatory C++ example in the
original seminar presentation.

The example illustrates reversible Boolean
operations. It does not simulate quantum
superposition, entanglement or measurement.

Compile using:

    c++ -std=c++17 xor_swap.cpp -o xor_swap
    ./xor_swap

## Depth Trade-off

A newly prepared educational scheduling example
showing how a longer path can produce a smaller
final scheduling depth under selected assumptions.

Run using:

    python3 depth_tradeoff.py

This example uses artificial initial depths
and fixed operation costs.

It is not a reproduction of Figure 3,
a complete routing heuristic or an independent
quantum benchmark.

## Scheduling Example Topology

The Python example uses a separate hypothetical
eight-node topology.

The two routes are:

- Short: 0, 1, 2, 3
- Long: 0, 4, 5, 6, 7, 3

The logical destination operand remains
at physical node 3.

The last connection is used to execute
the final two-operand gate, rather than
to insert another SWAP.

This example is independent of the original
poster illustration where the destination
operand is mapped to physical node 7.

Its initial depths and operation costs
are educational assumptions.

The expected final depths are 17 and 13.

It is not an implementation of DDRoute.
