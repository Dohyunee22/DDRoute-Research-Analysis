# DDPlace

## Objective

DDPlace is the initialization procedure
introduced by the original DDRoute authors.

Its purpose is to provide a convenient
initial logical-to-physical mapping.

## Algorithm Interpretation

1. Order the logical two-qubit gates by depth.
2. Map the operands of the first gate to
   two selected physical qubits.
3. Process the remaining two-qubit gates
   in depth order.
4. Assign unmapped operands using nearby
   available physical qubits.
5. Complete the mapping for any remaining
   logical qubits.

The first physical pair is selected randomly
in the procedure described by the paper.

## Mapping Cases

When both operands remain unmapped, the
procedure searches for two nearby free
physical positions relative to the last
assigned physical qubit.

When only one operand remains unmapped,
it searches for an available position close
to the already mapped operand.

## Data Structures

The complexity analysis describes the
use of a binary min-heap to manage the
front layer during depth-ordered traversal.

## Complexity

The paper reports O(g log n).

This is the authors' analysis rather than
a complexity proof independently established
by this research portfolio.

## Source

Annechini et al., DAC 2025,
Sections III-B and III-C.
