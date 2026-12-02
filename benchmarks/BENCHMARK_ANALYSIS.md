# Published Benchmark Analysis

## Evidence Source

All numerical benchmark results in this
directory originate from Annechini et al.,
DAC 2025, Section IV, Tables I and II.

They are not measurements produced by
this course-pairing research.

## 1. Experimental Environment

The original researchers evaluated several
quantum circuit benchmark suites against
different superconducting processor topologies.

| Architecture | Physical qubits |
|---|---:|
| Google Sycamore | 54 |
| Rigetti Aspen | 80 |
| IBM Eagle | 127 |
| IBM Osprey | 433 |
| IBM Condor | 1121 |

The reported experiments used CPU-based
compilation, with a three-hour compile-time limit.

This does not imply that the circuits were
experimentally executed on physical QPUs.

## 2. Evaluation Metrics

### Depth Ratio

$$
R(C)=\frac{D_{\mathrm{final}}(C)}
{D_{\mathrm{initial}}(C)}
$$

A smaller ratio represents less routing
depth overhead.

### Improvement

$$
I(C)=100
\frac{D_{\mathrm{baseline}}(C)
-D_{\mathrm{DDRoute}}(C)}
{D_{\mathrm{baseline}}(C)}
$$

## 3. Published Table I Results

| Qubits | SABRE | Stochastic | tket | Cirq | QMAP |
|---:|---:|---:|---:|---:|---:|
| 54 | 25.52 | 46.98 | 39.13 | 26.14 | 51.62 |
| 80 | 34.93 | 47.17 | 41.51 | 29.05 | 55.10 |
| 127 | 36.06 | 53.87 | 47.41 | 45.27 | 70.86 |
| 433 | 47.97 | 58.28 | 47.53 | 60.68 | 71.15 |
| Average | 36.88 | 52.02 | 43.02 | 40.92 | 62.56 |

Values represent percentage depth improvement
relative to the named comparison algorithm.

## 4. Scalability

For the largest reported Condor test case:

- Logical qubits: 500
- Physical topology: 1121 qubits
- SABRE depth ratio: 21.99
- DDRoute depth ratio: 6.51
- Reported depth reduction: 70.40%

Only DDRoute and SABRE completed all circuits
in the stated scalability experiment within
the three-hour compilation limit.

## 5. Gate Length Awareness

The authors evaluate three weighting metrics:

- 1-1-3
- 1-2-6
- 1/0-11-33

These metrics assign different costs to
single-qubit gates, CNOT and SWAP operations.

For the final metric, X and SX have cost 1,
RZ has cost 0, CX has cost 11 and SWAP has
cost 33.

The 500-logical-qubit comparison reports:

| Metric | SABRE | DDRoute | Improvement |
|---|---:|---:|---:|
| 1-1-3 | 581238 | 172020 | 70.40% |
| 1-2-6 | 1143512 | 329845 | 71.16% |
| 1/0-11-33 | 6183399 | 1761279 | 71.52% |

## 6. Compilation Runtime

The original paper reports a geometric mean
compilation speedup of 92.8 times.

The authors also acknowledge differences in
implementation languages between DDRoute
and the comparison implementations.

Consequently, this result should not be
interpreted as an isolated measure of
algorithmic superiority.

## 7. SWAP and Depth Trade-off

The original paper acknowledges that
algorithms such as SABRE and QMAP can
produce fewer additional SWAP operations.

Lower circuit depth therefore does not
automatically imply fewer gates or
higher experimentally measured fidelity.

## 8. Interpretation

The results support the value of depth-aware
optimization in the evaluated compilation
settings.

Generalization to other architectures,
noise models or physical execution requires
additional verification.

## Data Files

- published-depth-improvement.csv
- published-gate-length-results.csv

The files contain transcribed published
numerical results, not independently
generated benchmark data.

## 9. Additional Source Verification

The Table I average row is retained exactly
as reported in the original publication.

The reported average percentages do not all
equal the simple arithmetic means of the
displayed topology-level values.

The precise aggregation procedure cannot be
established from the table alone.

No replacement average is attributed
to the original authors.

Table II results are checked using:

    (baseline depth - DDRoute depth)
    / baseline depth * 100

The recalculated values agree with the
published percentages within 0.01 percentage
point, subject to rounding.

The 1-1-3 metric assigns a cost of 3
to SWAP operations.

It should not be confused with a metric
where every gate has a unit cost.

Similarly, the 1/0-11-33 metric is a
duration-aware weighting model, not a
direct measurement of physical execution time.

The reported 92.8-fold geometric mean
compilation speedup also reflects differences
in implementation languages and runtime
environments.

Independent reproduction remains necessary.
