# Quantum Routing Optimization

**Depth-Aware Circuit Compilation & Hardware-Constrained Graph Optimization**

Quantum Computing | Electronic Design Automation |
Graph Theory | Computational Optimization

## Research Abstract

Quantum circuit compilation requires reconciling
logical quantum operations with the connectivity
constraints of physical quantum architectures.

This research examines depth-aware qubit routing,
initial placement, dependency-driven scheduling,
and generalized graph optimization through a
technical investigation of DDRoute, presented
at the 62nd ACM/IEEE Design Automation Conference
(DAC 2025).

The study investigates how redefining conventional
optimization objectives can reduce computational
bottlenecks and improve scheduling efficiency
under hardware constraints.

## Research Focus

| Research Area | Technical Scope |
|---|---|
| Quantum Compilation | Logical-to-physical qubit mapping |
| Electronic Design Automation | Hardware-aware circuit optimization |
| Graph Theory | DAG and physical coupling graphs |
| Routing Algorithms | Generalized shortest-path evaluation |
| Scheduling | Dependency and depth-aware optimization |
| Mathematical Modeling | Cost functions and complexity |
| Performance Analysis | Published benchmark interpretation |
| Engineering Methodology | Objective redefinition and problem solving |

## Research Scope

This repository documents an interdisciplinary
research case study integrating data structures,
algorithms, and creative engineering methodology.

The original academic work includes a 31-page
research report, a 36-slide technical presentation,
a research proposal, and an academic poster.

Published DDRoute benchmark results are attributed
to the original authors. Independent implementation
and benchmark reproduction are not claimed.

**Primary research:**
[DDRoute — DAC 2025](https://doi.org/10.1109/DAC63849.2025.11133018)

---

## 01. Research Overview

This research case study investigates DDRoute,
a depth-driven qubit routing algorithm presented
at the 62nd ACM/IEEE Design Automation Conference
(DAC 2025).

The study examines how redefining an optimization
objective can address physical hardware bottlenecks
more effectively than focusing exclusively on
conventional proxy metrics.

It integrates two academic subjects:

- Data Structures and Algorithms
- Creative Thinking

The research was conducted as an interdisciplinary
course-pairing project in 2026.

## 02. Research Materials

| Material | Scope |
|---|---|
| Original research paper | DAC 2025 |
| Technical seminar presentation | 36 slides |
| Research proposal | 2 pages |
| Final research report | 31 pages |
| Academic poster | 23rd Course-Pairing Competition |
| Research category | Literature-based technical analysis |

## 03. Research Motivation

Current quantum processors impose constraints on
physical qubit connectivity, gate fidelity and
coherence time.

A logical quantum circuit may contain operations
between qubits that are not physically adjacent.

Routing algorithms address this mismatch by changing
the logical-to-physical qubit mapping through
additional operations such as SWAP gates.

However, minimizing the number of inserted SWAPs
does not necessarily minimize circuit depth.

DDRoute investigates this distinction by considering
the scheduling consequences of routing decisions.

## 04. Research Question

How can the redefinition of an optimization objective
from operation-count minimization toward depth-aware
scheduling improve the treatment of hardware
performance constraints?

The research also investigates whether this approach
can be generalized to other engineering domains.

## 05. Quantum Routing

The qubit routing problem involves:

- Logical quantum circuits
- Physical qubit connectivity
- Logical-to-physical mapping
- Coupling graphs
- SWAP insertion
- Gate scheduling

[Quantum Routing Fundamentals](algorithms/QUANTUM_ROUTING.md)

### Qubit Routing Mechanism

![Qubit Routing Mechanism](assets/qubit-routing-mechanism.png)

*Original course-pairing illustration with the
original OpenAI / ChatGPT (DALL-E) credit retained.*

**Figure errata:** After the third SWAP, logical
q0 is mapped to physical qubit 3, while logical
q3 remains mapped to physical qubit 7.

The final operation is between q0(3) and q3(7).
The original image is preserved without alteration.

## 06. Graph-based Circuit Representation

Quantum circuit dependencies can be represented
using a Directed Acyclic Graph (DAG).

Nodes correspond to quantum operations, while
directed edges represent dependency relationships.

The front layer contains operations whose
preceding dependencies have been resolved.

Physical connectivity must also be satisfied
before a two-qubit operation can be allocated.

[DAG and Depth Analysis](algorithms/DAG_AND_DEPTH.md)

### Quantum Circuit and DAG

[Refer to Figure 1 in the original paper](https://doi.org/10.1109/DAC63849.2025.11133018)

*Source: Annechini et al., DAC 2025, Figure 1,
with explanatory annotations from the seminar
presentation.*

### Gate, Qubit and Circuit Depth

[Refer to Figure 1 in the original paper](https://doi.org/10.1109/DAC63849.2025.11133018)

*Source: Annechini et al., DAC 2025, Figure 1,
with additional depth annotations.*

The first CNOT has gate depth 1 under the
paper's zero-based gate-depth convention.

The three logical qubits have depths of
4, 3 and 4. The circuit depth is therefore 4.

## 07. DDPlace and DDRoute

DDPlace provides a depth-aware initial mapping.

DDRoute subsequently addresses the routing problem
through three principal heuristic components:

1. Operand Selection
2. Optimal Path Selection
3. Optimal SWAP Selection

The algorithm also considers the scheduling
opportunities associated with single-qubit gates.

[DDPlace Analysis](algorithms/DDPLACE.md)

[DDRoute Analysis](algorithms/DDROUTE.md)

## 08. Generalized Distance Function

The original paper combines three routing costs:

- Depth contribution of the last SWAP
- Number of SWAP operations
- Impact on subsequent gate mappings

This objective incorporates scheduling information
into graph-based path selection.

[Cost Function Analysis](algorithms/COST_FUNCTION.md)

## 09. Computational Complexity

The paper reports the following complexities:

| Algorithm | Reported complexity |
|---|---|
| DDPlace | O(g log n) |
| DDRoute | O(g n^1.5 log n) |
| SABRE | O(g n^2.5) |

Here, g denotes the number of two-qubit gates
and n denotes the number of logical qubits.

The DDRoute analysis assumes a two-dimensional
coupling topology and an average routing distance
proportional to the square root of n.

[Computational Complexity](algorithms/COMPLEXITY_ANALYSIS.md)

## 10. Published Benchmark Results

The original authors evaluated DDRoute against
SABRE, StochasticSwap, tket, Cirq and QMAP.

| Published comparison | Depth improvement |
|---|---:|
| IBM Osprey, compared with QMAP | 71.15% |
| IBM Condor, 500 logical qubits, 1-1-3 metric, compared with SABRE | 70.40% |
| IBM Condor, 500 logical qubits, 1/0-11-33 metric, compared with SABRE | 71.52% |

These results are reported by the original authors.

They are not independently reproduced benchmark
results of this research portfolio.

[Benchmark Analysis](benchmarks/BENCHMARK_ANALYSIS.md)

## 11. Creative Engineering Analysis

This study interprets DDRoute using concepts
from creative problem solving:

- Problem Redefinition
- Framing Effect
- Anchoring Effect
- Cognitive Fixation
- ALU Evaluation
- 7CPS

The main research contribution is the interpretation
of objective redefinition as a transferable
engineering problem-solving methodology.

[Creative Problem Solving](research/CREATIVE_PROBLEM_SOLVING.md)

## 12. Engineering Applications

The proposed conceptual framework is extended to:

| Domain | Optimization perspective |
|---|---|
| Network routing | Latency and congestion |
| AI inference | End-to-end inference latency |
| Semiconductor systems | Performance, power and thermal constraints |
| Embedded systems | Response latency and resource efficiency |

These extensions are conceptual research proposals,
not experimentally validated implementations.

[Engineering Applications](research/ENGINEERING_APPLICATIONS.md)

## 13. Educational Examples

Two supplementary examples illustrate selected
fundamental concepts:

- C++ XOR swap
- Python scheduling and depth trade-off

These examples are educational demonstrations.
They are not implementations of DDRoute or
quantum hardware simulations.

See the examples directory.

## 14. Research Contributions

My work focused on technical literature analysis,
algorithm interpretation, published benchmark
analysis, research documentation, academic
presentation and interdisciplinary problem-solving.

The original DDRoute and DDPlace algorithms remain
the contributions of the original paper's authors.

[Research Contributions](CONTRIBUTIONS.md)

## 15. Research Limitations

This study does not claim:

- Independent invention of DDRoute or DDPlace
- Full algorithm reproduction
- Independent quantum benchmark measurements
- Execution on physical quantum processors
- Experimentally validated cross-domain extensions

[Research Limitations](research/RESEARCH_LIMITATIONS.md)

## 16. Original Research

Alessandro Annechini, Marco Venere,
Donatella Sciuto and Marco D. Santambrogio.

DDRoute: A Novel Depth-Driven Approach
to the Qubit Routing Problem.

62nd ACM/IEEE Design Automation Conference,
2025.

DOI: 10.1109/DAC63849.2025.11133018

- [Original Paper](https://doi.org/10.1109/DAC63849.2025.11133018)
- [Official DDRoute Repository](https://github.com/necst/ddroute)
- [References](references/REFERENCES.md)
- [Figure Credits](references/FIGURE_CREDITS.md)

---

Academic Research Portfolio / 2026

## 17. Academic Interpretation and Evidence

This portfolio is based on an interdisciplinary
research project rather than the invention
of a new quantum routing algorithm.

The contribution is the technical analysis
of published research and its connection
to creative problem-solving methodology.

Circuit depth, weighted scheduling cost,
compilation runtime, SWAP count and physical
execution fidelity are distinct metrics.

The original published results are used
as evidence for interpretation.

They are not independent experimental
results obtained by this portfolio's author.

[Detailed Technical Review](research/TECHNICAL_REVIEW.md)
