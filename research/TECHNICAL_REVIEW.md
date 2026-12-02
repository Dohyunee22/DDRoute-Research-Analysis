# Technical Review

## Primary Reference

A. Annechini, M. Venere, D. Sciuto,
and M. D. Santambrogio.

DDRoute: A Novel Depth-Driven Approach
to the Qubit Routing Problem.

DAC 2025.

DOI: 10.1109/DAC63849.2025.11133018

## Reviewed Academic Materials

- Original DDRoute publication
- 36-slide technical seminar presentation
- Course-pairing research proposal
- 31-page final research report
- Revised academic poster
- Three supplied explanatory illustrations

## Review Summary

| Topic | Technical interpretation |
|---|---|
| Qubit routing | Hardware connectivity constraints |
| DAG | Gate dependency representation |
| Front layer | Resolved predecessor dependencies |
| Gate depth | Longest dependency-path length |
| Qubit depth | Last-operation scheduling depth |
| Circuit depth | Maximum qubit depth |
| DDPlace | Depth-ordered initial mapping |
| DDRoute | Depth-driven routing heuristic |
| OPS | Generalized path selection |
| OSS | Incremental SWAP allocation |
| Gate costs | Weighted scheduling model |
| Benchmark data | Published author results |
| Creative framework | Interdisciplinary interpretation |

## Figure Corrections

The original routing illustration contains
incorrect logical-to-physical mapping labels.

After Step 3:

    q0 -> physical node 3
    q3 -> physical node 7

The final operation therefore acts on the
logical operands mapped to nodes 3 and 7.

The source image remains unchanged.

## Benchmark Interpretation

The original publication reports:

- 71.15 percent depth reduction against QMAP
  for the 433-qubit topology comparison.
- 70.40 percent reduction against SABRE
  for the largest Condor test using 1-1-3.
- 71.52 percent reduction for the 500-logical-qubit
  Condor case using 1/0-11-33.

These are published compilation results,
not independent hardware execution measurements.

## Research Contribution

The course-pairing research connects data
structures, algorithms and creative thinking.

Its central outcome is a conceptual framework
for identifying engineering bottlenecks and
reconsidering optimization objectives.

## Evidence Boundaries

The portfolio does not claim independent
invention of DDRoute, independent reproduction
of the published benchmarks or execution on
a physical quantum processor.

The supplementary programs demonstrate
classical XOR swapping and hypothetical
scheduling-depth trade-offs only.

## Publication Review

The routing illustration is published. The two annotated paper figures are preserved privately.

Third-party figure reuse requires applicable
permission or an appropriate reuse license.

Full source PDFs and presentations containing
identifying information are not included.

The original paper is referenced through its DOI.
