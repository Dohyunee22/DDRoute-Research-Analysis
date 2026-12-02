# Depth-aware Generalized Distance Function

## Original Formulation

The original paper defines the routing metric:

$$
\delta(\tilde p)=
\delta_{\mathrm{depth}}(\tilde p)
+\delta_{\mathrm{swap}}(\tilde p)
+\delta_{\mathrm{next}}(\tilde p)
$$

## Components

### Depth Contribution

The depth of the last SWAP on the candidate path.

### SWAP Contribution

The number of SWAP operations along that path.

### Subsequent Mapping Contribution

A score reflecting how the resulting mapping
affects operands of upcoming logical gates.

Moving future operands farther apart introduces
a penalty, while moving them closer introduces
a discount.

## Relationship to Graph Algorithms

The authors describe an implementation based
on Dijkstra's shortest-path procedure.

The generalized cost differs from a fixed
unweighted graph distance because it incorporates
mapping and scheduling information.

## Technical Interpretation

The key innovation is not simply replacing
one shortest-path algorithm with another.

It is redefining the metric that determines
which path is preferable.

Because the look-ahead score includes discounts
and depends on mapping changes, conventional
shortest-path optimality conditions should not
be assumed without further analysis.

## Limitation

This portfolio interprets the published
heuristic. It does not independently establish
the mathematical optimality of the cost function.

## Source

Annechini et al., DAC 2025,
Section III-A.2.

## Path-dependent Cost Considerations

The look-ahead term may include penalties
and discounts based on subsequent mappings.

The depth term also depends on the scheduling
state produced along a candidate path.

Consequently, the generalized distance
should not automatically be treated as
a conventional fixed, nonnegative edge weight.

The original paper describes a Dijkstra-based
procedure. Establishing general optimality
for this path-dependent cost would require
further mathematical analysis.
