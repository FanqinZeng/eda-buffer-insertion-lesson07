# Which edge needs a buffer?



## 00:00:00.000 · Which wire should we inspect first?



This tree has three edges. With a transition time limit of ninety-six, which edge would you flag first?

Follow the driver to the junction and its two receivers. Each original edge has an identity. The output records buffer candidates.

Make a prediction before calculating. Keep each measurement, decision and candidate location for the next design check.



## 00:00:27.733 · Turn the decision into six lines



Index the nodes by name. Take one edge in input order. The cursor starts on the first original edge.

Measure routed length, read resistance and capacitance per unit length, and look up the load at the receiving endpoint.

Compute transition time before comparing it. Append a record only for a violation. Either way, advance to the next original edge.



## 00:00:55.733 · Why does the first edge pass?



The first edge runs four units from D to S zero. Both wire parameters are one, and its endpoint load is one.

Multiply two point two by four, then by five. Forty-four passes the limit of ninety-six. The list stays empty and the cursor advances.



## 00:01:17.067 · Measure the second edge



The second edge starts at S zero. Travel horizontally from five to nine. The distance so far is four units.

Now move from a vertical coordinate of four to two. Add two units, giving a Manhattan length of six.



## 00:01:35.633 · Build the transition estimate



Multiply each wire parameter by six. This gives six units of resistance and six units of wire capacitance.

Look up the load of one point five at S one. Add it to the wire capacitance to get seven point five.

Multiply resistance and total capacitance by the first-order factor of two point two. The result is approximately ninety-nine normalized time units.



## 00:02:04.433 · Locate the violating edge’s candidate



Ninety-nine exceeds ninety-six plus tolerance. Enter the insertion branch and locate the halfway point along the routed wire.

Half of six is three. Walk three units right from S zero to eight, four. The site lies before the bend.

The teacher code averages the coordinates, giving seven, three. That cross is off the bend. This lesson uses halfway routed distance.



## 00:02:34.500 · Why flag only one of two equal wires?



Append the second edge, cell type and site to the list. Move to the third edge while keeping that record.

The third edge also has length six, but its load is only one point two. Its estimate is about ninety-five point zero four.

A length-only rule treats those two wires alike. Including their loads singles out the second edge at this limit.



## 00:03:02.333 · Separate wire and receiver contributions



Expand the expression. The teal wire-capacitance term contains length twice, so it grows with the square of length.

The gold term comes from receiver load. With that load fixed, it grows linearly with length. Add both parts for the estimate.



## 00:03:23.167 · Double the wire length



Fix both wire parameters and receiver load at one. At length two, eight point eight plus four point four gives thirteen point two.

At length four, the terms become thirty-five point two and eight point eight, totaling forty-four. Doubling length quadrupled the wire term.

At length eight the total reaches one hundred fifty-eight point four. Compare all three bars on the same scale to see the acceleration.



## 00:03:54.200 · Vary resistance alone



Hold length at four, unit capacitance at one and load at one. Set unit resistance to one half, one, then two.

The estimates are twenty-two, forty-four and eighty-eight. Resistance multiplies the entire expression, scaling both contributions together.



## 00:04:14.233 · Vary wire capacitance alone



This time fix unit resistance at one. Vary unit capacitance from one half to one and then two. Keep length and receiver unchanged.

The estimates are twenty-six point four, forty-four and seventy-nine point two. The gold load term stays at eight point eight while the wire term changes.



## 00:04:35.967 · How many candidates survive each limit?



Return to the original three edges with fixed electrical parameters. A limit of eight gives three candidates. At forty-four, the short edge passes, leaving two.

At ninety-five point zero four, the third edge also passes. Only the second remains. Moving to ninety-six leaves the same single candidate.

At ninety-nine all three pass. The threshold moves but the edge estimates stay fixed, so the count drops in steps.



## 00:05:08.933 · What exactly does the program compare?



Compare the unrounded estimate with the limit plus one billionth. Equality with that right-hand side passes.

Both limits here sit very close to ninety-nine. One passes inside tolerance, while the other crosses it and generates a candidate.

Read both actual floating-point operands in the lab trace. The chart’s shortened labels do not contain enough digits to recover this decision.



## 00:05:37.033 · Two records at the same site



Tighten the limit to eight. Both outgoing edges violate. They follow the same horizontal leg before turning toward different endpoints.

Both halfway sites are eight, four. Keep separate records keyed by edge, plus the root-edge record. The total is three.

Turning coincident candidates into physical cells requires shared-wire and placement decisions. Those decisions come after this edge scan.



## 00:06:07.433 · Count checks on sixteen edges



Switch to a sixteen-edge chain. Lengths one through four repeat four times. The limit is twenty and all three electrical parameters are one.

The last two edges of the first group violate. As the cursor enters the next group, processed edges never reenter the queue.

At the end, the counters show sixteen checks and eight candidates. With nodes indexed, each original edge requires just one check.



## 00:06:38.267 · Can a degenerate edge trigger insertion?



Coincident endpoints give zero routed length and zero wire resistance. Even with receiver load, the edge passes a zero limit.

Keep length four but set unit resistance to zero. Capacitance remains, yet the estimate is zero. The model depends on resistance.



## 00:06:58.600 · How far can an edge see?



Return to the tree. Raise the S one load from one point five to three. The second estimate rises from about ninety-nine to one hundred eighteen point eight.

The root edge still reads forty-four because it only consults the load at S zero. This exposes downstream capacitance omitted by the local screen.

To verify timing after insertion, model the new wire segments and buffer electrically, then analyze the branch loads.



## 00:07:29.067 · Test your prediction with one parameter



Choose the limit of ninety-six in the lab. Change only the S two load from one point two to one point five. Predict the additional record.

The long edges now have equal lengths and loads. Both generate candidates. Explain your prediction with edge identity, estimate and site, then verify it in Python.
