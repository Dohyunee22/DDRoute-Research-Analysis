# DDRoute Algorithm Analysis

## Purpose

DDRoute transforms a logical circuit into
a hardware-compatible physical circuit.

Its primary objective is to reduce routing
depth overhead through heuristic scheduling.

## 1. Front Layer

The algorithm examines gates whose preceding
dependencies have been resolved.

If the operands of a two-qubit gate are
mapped to connected physical qubits, the gate
can be allocated subject to the hardware model.

The circuit and dependency representation
are updated accordingly.

## 2. Operand Selection

When routing is necessary, the algorithm
selects an operand for mapping adjustment.

The heuristic considers the depth of the
corresponding physical qubit and its neighbors.

The aim is to reduce the scheduling delay
associated with additional SWAP operations.

## 3. Optimal Path Selection

The selected operands are connected through
a path in the coupling graph.

Unlike simple shortest-distance routing,
the procedure considers a generalized
depth-aware distance metric.

The metric combines SWAP depth, SWAP count
and effects on upcoming gate mappings.

## 4. Optimal SWAP Selection

Instead of immediately inserting every SWAP
on the selected path, the algorithm allocates
the first SWAP and updates the mapping.

It then reevaluates the routing situation.

This creates opportunities for other operands
and independent operations to be considered.

## 5. Single-Qubit Scheduling

Single-qubit gates are not subject to the
same connectivity restrictions as two-qubit gates.

The algorithm postpones their allocation
where possible and uses available scheduling
gaps before appropriate SWAP operations.

The ordering dependencies of the original
circuit must remain satisfied.

## 6. Gate Length Awareness

The routing evaluation can incorporate
different costs for different gate types.

This supports a weighted scheduling objective
rather than treating every operation as having
an identical duration.

## Interpretation

DDRoute is a heuristic.

The use of the term optimal within component
names does not establish global optimality
of the complete routing solution.

## Source

Annechini et al., DAC 2025,
Section III-A and Figures 2 and 3.

## Additional Detail: Path Reuse

After the first selected SWAP is inserted,
DDRoute reevaluates the routing target.

If the logical operands have become adjacent,
the corresponding gate can be allocated.

Otherwise, the operand-selection procedure
is performed again.

When the selected operand remains unchanged,
the algorithm can reuse the remaining path.

When another operand is selected, the previous
path is discarded and path selection is repeated.

This behavior allows the algorithm to reconsider
routing priorities as the physical mapping changes.

Source: Section III-A.3 of the original paper.

## Additional Detail: Single-Qubit Scheduling

Before inserting an original two-qubit gate,
the relevant postponed single-qubit operations
must be scheduled in their required order.

For an inserted routing SWAP, the procedure
may allocate postponed single-qubit gates
on the operand with smaller accumulated depth.

This can use the existing scheduling gap
between the two physical operands.

The procedure stops when the available gap
is filled, a subsequent two-qubit operation
is encountered, or the circuit ends.

This reduces avoidable depth contribution
while preserving required gate dependencies.

Source: Section III-A.3 of the original paper.
