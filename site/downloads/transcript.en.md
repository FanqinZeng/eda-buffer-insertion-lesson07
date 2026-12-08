# Which edge needs a buffer?



## 00:00:00.000 · Which wire needs a buffer?



Start at driver D, reach S zero, then branch to two receivers. The scan visits just the three original edges.

Follow the highlighted edge. Estimate its transition time before insertion, then decide whether to place one buffer.



## 00:00:18.033 · Measure along the bend



From S zero to S one, go four units right and two down. The Manhattan length is six.

A straight line between the endpoints would underestimate the routed length in this model.



## 00:00:33.033 · Turn length into transition time



With unit resistance and capacitance per length, a length of six gives six units of each.

Add the endpoint load of one point five. Two point two times six times seven point five gives ninety-nine normalized time units.



## 00:00:50.867 · Compare three edges with one limit



The estimates are forty-four, ninety-nine and ninety-five point zero four. The dashed limit is eight. Each edge gets a buffer.

The final two wires have equal lengths. Their bars differ because their receivers have different loads.



## 00:01:09.033 · Place the buffer on the wire



Walk three units from S zero, halfway along the route. Place the buffer at eight, four.

Averaging the endpoint coordinates gives seven, three. The cross falls off the wire, so this lesson uses half the routed length.



## 00:01:26.733 · Move the limit through a decision



Raise the limit. The short edge passes first, then the lighter long edge. At ninety-nine, the insertion count is zero.

Equality passes. The teacher implementation adds one billionth to the limit for the floating-point comparison.



## 00:01:45.267 · Test what the branch can see



Raise the load at S one from one point five to three. Its incoming edge estimate rises. The sibling branch keeps its value.

The root edge still reads forty-four. This local model uses the immediate endpoint load and omits the combined downstream load.



## 00:02:04.667 · Know when the scan stops



Stop after the last original edge. An edge gets at most one insertion, and new segments do not reenter the queue.

Try a limit of ninety-six. Predict the single edge that gets a buffer, then step through the scan. Timing after insertion needs a separate analysis.
