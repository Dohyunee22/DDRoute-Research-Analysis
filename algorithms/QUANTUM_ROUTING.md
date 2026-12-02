# Quantum Routing Fundamentals

## Logical and Physical Qubits

Logical qubits represent the abstract operands
of a quantum circuit.

Physical qubits represent the available
hardware resources.

A mapping function associates each logical
qubit with a physical qubit.

## Coupling Graph

The coupling graph represents available
physical connections.

Vertices represent physical qubits.
Edges describe supported interactions.

Actual connectivity and gate direction
depend on the target architecture.

## SWAP Operations

A SWAP exchanges the quantum states of
two qubits.

In a standard decomposition, a SWAP can
be represented by three CNOT gates.

Routing changes the physical mapping of
logical qubits to satisfy hardware constraints.

## Operation Count and Depth

The number of operations is distinct from
the number of sequential scheduling layers.

Independent operations may be executed
in parallel when hardware constraints permit.

Consequently, a routing solution with fewer
SWAPs is not necessarily the solution with
the smallest circuit depth.

## Research Significance

DDRoute investigates a scheduling-aware
objective while retaining hardware connectivity
requirements.
