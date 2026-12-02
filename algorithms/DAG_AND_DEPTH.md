# Directed Acyclic Graph and Circuit Depth

## 1. Graph Representation

A quantum circuit can be represented by a
directed acyclic graph.

- Vertices: quantum gates
- Directed edges: gate dependencies
- Front layer: nodes without incoming edges
- Back layer: nodes without outgoing edges

The graph supports dependency-aware scheduling.

## 2. Gate Depth

Following the definition in the original paper,
gate depth is the length of the longest path
from a front-layer node to the given gate.

A gate in the initial front layer has depth zero
under this convention.

## 3. Qubit Depth

For a qubit with at least one operation,
qubit depth is one plus the longest path length
to its last gate.

An unused qubit may be assigned depth zero.

## 4. Circuit Depth

The circuit depth is the maximum qubit depth.

$$
D(C)=\max_{q\in Q}d(q)
$$

## 5. Example from the Original Paper

The circuit in Figure 1 contains three qubits,
three Hadamard gates and three CNOT gates.

| Qubit | Depth |
|---|---:|
| q0 | 4 |
| q1 | 3 |
| q2 | 4 |

Therefore:

$$
D(C)=\max(4,3,4)=4
$$

## 6. Weighted Scheduling Depth

In a simplified dependency-based scheduling model:

$$
T(v)=\tau(v)+\max_{u\in Pred(v)}T(u)
$$

For a node without predecessors,
the maximum term is defined as zero.

The overall weighted depth is:

$$
D_{\tau}(C)=\max_{v\in V}T(v)
$$

The duration parameter represents an assigned
gate cost or execution duration.

Unweighted circuit depth is not identical
to measured physical execution time.

## Source

Annechini et al., DAC 2025,
Section II-A and Figure 1.
