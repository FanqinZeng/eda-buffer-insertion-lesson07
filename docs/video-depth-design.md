# Buffer Insertion 07 · Expanded walkthrough

The 17-scene film first runs the original-edge algorithm on the teacher net at a limit of 96, then varies a single electrical or geometric input at a time. Its 45 aligned narration units control diagram and pseudocode state through the measured cue boundaries. Both language renders use the same JS-exported fixture traces. Numeric summaries use normalized units and rounded labels; tolerance comparisons print the two actual floating-point operands. Unit tests use an independent Python calculation.

| Question | Evidence in the film | What the example supports |
| --- | --- | --- |
| Which edge deserves a candidate? | challenge, e0/e1/e2 at limit 96 | Trace L, R, C, endpoint load, slew, comparison, edge ID and site, then advance. One record remains for e1. |
| Can length alone explain the outcome? | Two length-six branches, loads 1.5 and 1.2 | Endpoint load distinguishes 99 from 95.04 and selects e1 alone. Both have the same length. |
| Why do long wires stand out? | L2/L4/L8, with r=c=Cload=1 | Wire contribution is quadratic in L. Receiver contribution is linear. Totals 13.2/44/158.4. |
| Which parameter changes both terms? | r0.5/r1/r2 and c0.5/c1/c2 | Resistance scales both; wire capacitance leaves the load term untouched. |
| How selective is the screen? | limit8/44/95.04/96/99 | Counts 3/2/1/1/0 as the decision boundary moves. Geometry and pre-insertion estimates remain fixed. |
| How are near ties decided? | Two limits within a few billionths of 99 | Compare full floating-point operands using the teacher’s absolute 1e-9 tolerance. |
| Which point belongs to the wire? | e1 HV halfway site (8,4), coordinate mean (7,3) | The selected point lies halfway along the specified HV path. The two outgoing edges own distinct records at the same site. |
| How much scanning is required? | scale, 16 actual original edges; eight violate | One check per original edge after indexing nodes in this implementation. Source indexing/validation costs O(V+E) total here. The upstream helper repeatedly looks up edges and rebuilds maps. This is an operation count, not a timing benchmark. |
| Where does the model cease to explain timing? | zeroLength, zeroR, heavy | Zero resistance yields zero slew even with load; raising S1 load does not affect e0 in this local model. Post-insertion timing requires a new circuit analysis. |
| How can learners apply the reasoning? | equalLoads at limit 96 | Increasing only S2 load to 1.5 makes both long edges violate. Recompute in the web lab and Python. |

The renderer uses route traversal, code-line highlighting, queue movement, side-by-side records, wire/load contribution bars, threshold decisions and sixteen measured scan visits. The 24 fixture inputs are published in site/downloads/examples.json. The exported video/data.json includes indexed scan progress, contribution terms, summed capacitance, routed and coordinate midpoints, and exact decision operands.
