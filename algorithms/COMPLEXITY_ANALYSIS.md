# Computational Complexity

## Variables

- n: number of logical qubits
- g: number of two-qubit gates

## DDPlace

Reported complexity:

$$
O(g\log n)
$$

The paper associates this result with
depth-ordered gate traversal and binary
min-heap operations.

## DDRoute

Reported complexity:

$$
O(gn^{3/2}\log n)
$$

The paper considers a two-dimensional
coupling topology.

Under its average routing-distance assumption,
the number of SWAPs per two-qubit gate
is proportional to the square root of n.

The generalized path calculation contributes
an O(n log n) factor in the stated model.

Thus:

$$
O(g\sqrt n)\cdot O(n\log n)
=O(gn^{3/2}\log n)
$$

## SABRE

The related-work section reports:

$$
O(gn^{5/2})
$$

## Interpretation

The complexity comparison provides insight
into the scalability motivations of DDRoute.

These expressions depend on the assumptions
used in the respective algorithm analyses.

They are not universal runtime guarantees
for arbitrary coupling graphs, input circuits
or implementations.

## Source

Annechini et al., DAC 2025,
Sections II-C and III-C.

## Assumptions and Critical Interpretation

The stated DDRoute complexity uses an average
routing-distance assumption for a 2D topology.

The analysis combines the estimated number
of SWAP insertions with path recomputation costs.

The physical graph size, graph diameter,
logical-to-physical qubit ratio and data
structure implementation can affect runtime.

An average-distance assumption is not itself
a universal worst-case distance bound.

The stated expression should therefore be
reported as the original authors' analysis
under their specified model.
