# Which edge needs a buffer?

## The question

A slow transition takes a long time to change logic level. Given a budget for this transition time, where would you try a buffer first? In this exercise the driver D connects to S0. S0 receives the signal and branches to S1 and S2. We inspect the three original edges once in input order. At most one BUF_X1 is recorded per edge.

## Read geometry as an electrical estimate

Pick an edge with endpoints a and b. In this lab the wire runs horizontally first, then vertically. Let L = |xb − xa| + |yb − ya|. Resistance R = rL and wire capacitance C = cL. Read the load Cload at b. Our lumped model gives s = 2.2 R (C + Cload). The factor 2.2 approximates the 10%–90% transition of a first-order RC response. A larger s means a slower transition. Use normalized length, resistance, capacitance and time units throughout. A physical time value in picoseconds requires calibrated units and parameters.

Keep slew distinct from propagation delay. The teacher’s separate Elmore delay helper uses R(C/2 + Cload). The slew check here uses all of C. Parameters cin, rout and delay in the library would matter to a post-insertion analysis. This scan does not use them to certify its result.

## Work through the teacher net

D=(1,4), S0=(5,4), S1=(9,2), S2=(9,6). Set r=c=1. For e0, length is 4 and the receiving load is 1, so s = 2.2 × 4 × (4+1) = 44. For e1, length is 4+2=6 and load is 1.5, so s = 2.2 × 6 × 7.5 = 99. For e2, the same length sees load 1.2, so s = 2.2 × 6 × 7.2 = 95.04.

At limit 8 the scan returns three insertions. Their along-wire sites in edge order are (3,4), (8,4) and (8,4). The final two HV paths share a horizontal leg on this drawing. Each edge owns a distinct insertion record even when the markers overlap. Physical legalization or consolidation of shared wire would require a different model.

## The boundary is executable

Pass exactly when s ≤ limit + 0.000000001. At limit 99, all three edges pass. At 98.9999999995 the excess on e1 is only five ten-billionths and still passes. At 98.999999998 the excess is two billionths and e1 violates. Enter the full decimal threshold in the lab. At 96 the difference in endpoint load separates the two equal-length long edges.

The hand calculations above use decimal arithmetic. The live implementation uses binary floating point. For example, e1 evaluates to 99.00000000000001. At limit 98.999999999 the evaluated limit plus tolerance is 99, so e1 violates. The trace prints both computed operands at round-trip precision. The chart rounds its labels for readability.

Lowering a fixed limit can only maintain or increase the insertion count because the slew estimates are independent of the threshold. The count is a staircase, with a jump when a fixed edge moves from pass to violation. Changing the input geometry or loads also changes the heights of the bars.

## A coordinate midpoint can miss the wire

The pinned teacher solver places a buffer at ((xa+xb)/2,(ya+yb)/2). For e1 that produces (7,3), off its specified HV route. This lab instead walks L/2 on the route. Horizontal motion consumes min(|dx|, L/2) in the sign of dx. Use the remaining distance vertically in the sign of dy. For e1, three horizontal units from S0 reach (8,4) before the bend. On a purely vertical edge the entire step is vertical. A zero-length edge has zero wire resistance and zero estimated slew, so it passes any nonnegative limit.

## What the scan omits

Increase the load on S1 from 1.5 to 3. The e1 estimate becomes 118.8. The e0 estimate remains 44 because its endpoint is S0. A physical upstream driver can see downstream branch capacitance. The teacher solver uses the immediate endpoint load despite a source comment mentioning a sum. The teaching fixture supplies every receiver load explicitly.

Every original edge is processed once; no new segment enters the input list. The teaching decision therefore terminates in O(V+E) time including node indexing. It produces candidate buffers and their pre-insertion measurements. Recompute the resulting circuit with a buffer model and downstream capacitance to determine whether post-insertion timing meets a constraint. A Van Ginneken-style algorithm instead retains alternative downstream capacitance and delay options and compares them. That optimization solves a different problem from this scan.

## Reproduce the experiment

Load Separate long edges in the lab. Predict the insertion count, advance through all three edges, and compare the trace to the independent Python reference. In Python choose the threshold sweep and replace the limits with your own precise decimals. Complete the exercise by writing the violation predicate. The included checks cover equality, both sides of tolerance and the teacher fixture. Download reference.py and examples.json together to run the reference with python3 reference.py.

## Source

Adapted from Yongfu Li’s eda-learning, courses/learn_buffering/module02-07-slew-driven and common/bufutil.py, solvers.py, tiny_buf.json, revision 003bcd49e3794e6cfd2680181cdbd347d673ad07. The routed midpoint and the explicit HV geometry are authored conventions in this lesson. Retained source snapshots document the distinction.
