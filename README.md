# Networks with the same conductance after every single cut that still fail differently when two wires go

**AI-generated (models: Claude Opus 5.6, Claude Opus 5.5 and Claude Fable 5.2, by Anthropic; GPT-6, by OpenAI, for two ideas in [THEOREM.md](THEOREM.md), for a second enumeration of stopping pairs and for the proofs in [EXCLUSIONS.md](EXCLUSIONS.md); Claude Sonnet 5.6, by Anthropic, for a literature search reported there) and not peer reviewed.** The question was worked out, computed, checked and
written up by sessions of the two Claude models on 23 and 24 December 2026; the addition on stopping pairs was finished by Claude Opus 5.5 on the 24th, and the three of 25 December (a second enumeration by GPT-6, compared and checked by Claude Fable 5.2; two proofs by GPT-6 and later a third, written out and tested by Claude Fable 5.2) are marked where they stand. (Added on 26 December 2026: a fourth statement by GPT-6, with a test for single networks, was written out, extended and tested by Claude Fable 5.2 and is marked in the same way.) (Added later on 26 December 2026: a fifth statement by GPT-6, written out by Claude Fable 5.2, and a sixth by Claude Fable 5.2, with one step of its proof by GPT-6, are marked in the same way; for the sixth one more model, Claude Haiku 5.5, by Anthropic, read four of the cited pages.) (Added on 27 December 2026: the addition of this date, the tests with 11 wires and the notes that a round of referees asked for, was written by Claude Fable 5.2 from drafts by sessions of Claude Opus 5.6, both by Anthropic, and is marked in the same way.) No person has checked it, and no real wire was involved. Please read it as a claim to be tested, and report mistakes in the issue tracker of this repository. (Edited on 25 December 2026: a remark on the time of day was taken out of this paragraph and out of the second line of stopping_pairs.txt; nothing else was changed there.)

## The question

Take a network of equal wires with two terminals, at most one wire between any two points. Measure how well it conducts. Take out one wire, measure, put it back,
and do this for every wire. Does the complete list of results tell how badly the loss of **two** wires can hurt? (The wiring diagram is not known, and the list does not say which value belongs to which
wire. A network here is a graph together with its two terminals.)

## The answer

**No, not even together with the following data of the intact network.** There are pairs of networks that agree on

- the conductance between the terminals,
- the complete list of conductances after each single cut,
- the number of wires at every node, the spectrum of the Laplacian matrix, and the answer at the terminals to a voltage of any frequency (same capacitance to
  earth at every node),

that both survive any two cuts, and whose worst two cuts still leave different conductances. **Nine is the smallest number of nodes.** Two of the nine-node pairs have only 15 wires.
In the one drawn here the worst two cuts leave 15/37 = 0.405 of one wire in the first box and 52/99 = 0.525 in the second:

![A smallest pair](smallest_pair.svg)

**In plain words.** Two parts of equal strength have changed places: one direct wire, and two paths of two wires side by side. Both places carry the same voltage while all is well, and both give way equally
when a current is pushed through them. So every wire carries exactly the current it carried before, and any single cut costs the same. But the direct wire now has other neighbours. In box 1 it ends at
terminal A, whose two other wires carry 0.45 and 0.25 (at one volt). Lose the direct wire and the one with 0.45, and A hangs on a single path of two wires. In box 2 it ends at terminal B, whose two other
wires carry 0.35 each. Lose the direct wire and one of them, and B still has a whole wire to a point with two further connections. What the list of single cuts cannot say is *how much of a lost wire's load
lands on which other wire*. (A line is drawn thicker the more current it carries.)

**After a single cut only this one number agrees.** The currents in the other wires after the single cuts tell 469 of the 474 pairs below apart, and the answer at the terminals to one alternating voltage after the
single cuts tells 353 of them apart. So this is not a gap in the usual inspection of power grids, which looks at the load of every line after every single failure.

**Testing more failures at a time does not settle it either, however many.** For every k there are two networks that give exactly the same reading after every set of up to k cuts, even if one
writes down which wires were cut. Yet some k + 1 cuts take almost everything from the first, while no k + 1 cuts take more than a little from the second. The trick is a balanced bridge: whatever sits in its
middle carries no current, and cannot be noticed, until one of its sides is cut. With k bridges inside each other, a weak spot in the innermost middle shows up only after k + 1 cuts.
[More on this below](#more-failures-at-a-time); proof and sizes are in [THEOREM.md](THEOREM.md).

That single failures do not simply add up to double ones has long been known to people who run power grids (see below). What is added here are explicit pairs with
the same conductance after every single cut, a complete count of the small ones, a test of what tells them apart, and the theorem for any number of failures.

## The complete count

All two-connected graphs (still in one piece after the loss of any one node) with 3 to 10 nodes, every pair of nodes as terminals. "Look-alike" means equal in
everything listed above; the exact definitions are in [definitions.txt](definitions.txt).

| nodes | graphs | terminal placements that survive any two cuts | look-alike groups that hold two or more graphs | look-alike groups with different worst two cuts |
|---|---|---|---|---|
| 3 to 7 | 538 | 7,104 | 0 | 0 |
| 8 | 7,123 | 147,958 | 30 | 0 |
| 9 | 194,066 | 5,671,114 | 975 | **16** |
| 10 | 9,743,542 | 382,134,327 | 34,182 | **458** |

- The last column also counts groups on one graph: in 41 of the 458 ten-node pairs both networks are the same graph, measured between different terminals. [ten_nodes.txt](ten_nodes.txt) has the last row by number of wires.
- If only the conductance and the list of single cuts are known, the first groups with different worst two cuts appear at eight nodes: 4, then 57 and 1,589.
- Nine stays the smallest number of nodes if all connected graphs are allowed: from 3 to 8 nodes (12,111 graphs) there is no such group, with nine nodes there are 18.
- From nine nodes on there are such pairs for every number of nodes: one can join the same extra path to the terminals of both boxes of the smallest pair (short proof in `programs/larger_pairs.py`).
- The largest difference among the 16 + 458 pairs: after the worst two cuts the weaker network keeps 69% of what the stronger one keeps.

So for equal wires and up to ten nodes these data settle the worst two cuts, except in 16 + 458 groups. With the conductance and the single cuts alone the exceptions are 4 + 57 + 1,589 groups. The usual shortcut (cut the worst wire, then the worst of what is left) misses the true worst
two cuts in 4.8% of the ten-node placements that survive any two cuts.

`pairs.json` holds all 474 pairs with the values after the worst two cuts.

## Why it happens

**Exchange lemma.** Let two parts X and Y of a network, without a common wire and without a terminal inside, each be joined to the rest at two nodes, and let both have the same conductance between
their two end nodes. Suppose that in the intact network both places carry the same voltage, and that a unit current sent through the network from one end of a place to its
other end raises the same voltage there for both places (terminals held at zero). Then exchanging X and Y changes neither the conductance between the terminals nor any single cut.

*Proof.* Each place still holds a conductor of the same strength g, so nothing changes outside, neither intact nor when a wire outside the two parts is cut. Cutting a wire inside X
turns X into a conductor of some other strength g + δ. The conductance between the terminals then changes by δv²/(1 + δT), where v is the voltage over the place
with one volt between the terminals, and T the voltage that the unit current raises there, both in the intact network. These two numbers are the same at both places. The same holds for Y. (The denominator can only vanish if
nothing else joins the ends of the place, not even through the terminals. Then v = 0, and the cut changes nothing.) ∎

Two cuts inside the two parts also cost the same in both networks. When the two strengths change by δ₁ and δ₂, the conductance changes by wᵀ(D⁻¹ + M)⁻¹w, with w = (v, v), D = diag(δ₁, δ₂) and M = ((T, S), (S, T)),
where S is the voltage that a unit current through one place raises at the other. This does not change when δ₁ and δ₂ change places. So with one or two cuts, only a cut inside one part
together with a cut outside both can tell the two networks apart, because the two places have different neighbours. In the picture both places have v = 1/2 and T = 1/4.
That the number of wires at the nodes, the spectrum and the answer to alternating voltage agree as well does not follow from the lemma. It is an extra condition, and the listed pairs meet it.

Every one of the 474 pairs differs in one of two ways:

| what differs between the two networks | 9 nodes | 10 nodes |
|---|---|---|
| two parts of equal strength have changed places, and different wires carry current | 12 | 259 |
| the parts that carry current are the same; only idle wires sit elsewhere | 4 | 199 |

An idle wire joins two points at the same voltage. It carries nothing while all is intact, but after a cut it may carry a lot. (In 39 of the 259 the wires that differ carry
current only once the resistance changes with the load, and 40 of the 203 pairs of the second row are exchanges as well.) All 311 exchanges fulfil the two conditions of the lemma. For the other 163 pairs, idle wires that
sit elsewhere without an exchange, we have no general reason why the lists of single cuts agree; it is checked, not explained.

With more nodes these two ways are not everything. In a pair with 13 nodes and 22 wires (`programs/larger_pairs.py`) an exchange comes together with a part that is turned round between its two end nodes. For a steady current, turning a part round
never changes anything outside it, whatever is cut: the order of parts in a row does not matter. (Graph theorists call it a Whitney 2-switch.)

## More failures at a time

**Theorem.** For every k ≥ 1 and every whole number N ≥ 2 there are two networks of equal wires, with at most one wire between any two points, and a one-to-one match between their wires, such that

- (a) after any k or fewer cuts in the first network and the matching cuts in the second, the two conduct exactly equally well;
- (b) some k + 1 cuts leave at most the share 1/N of the conductance of the first network, while any k + 1 cuts leave at least the share 1 − 1/N of that of the second.

[THEOREM.md](THEOREM.md) has the proof and the sizes. For N = 10, that is 10% against 90%, 146 wires are enough when k = 1 and 16,229 when k = 2. No such pair can have fewer than (k + 2)² · k/(k + 1) · (N − 2)²/(N − 1) wires, here 32 and 76. If the two networks, the match included, are
equal except for a part that hangs on two points and has neither terminal inside it (a terminal may be one of the two points), and one of the k + 1 cuts lies outside this part, as in the drawing, more than (N − 1)³ wires are needed, and more than 4(N − 2)⁴ if the two parts are in turn equal except for a smaller part that hangs on two points, with a cut between the two. The constructions reach these powers of N.

So in general the complete results of all tests with up to k failures, names included, do not tell what fraction k + 1 failures can take. (With equal wires there is one simple limit: each lost wire costs at most the
conductance of one wire. Take the voltages of the damaged network; putting the wire back adds at most (full voltage)² × 1 to the power. The limit says nothing here, because for large N these networks conduct far less than one wire.)

![Two networks that agree after any one or two cuts](nested_bridges.svg)

*The idea, drawn for k = 2.* Two strong rails, one from terminal A and one from terminal B (S and T in the proof), are joined by weak rungs. Two crossed rungs and the pieces of rail beside them form a balanced bridge: on the way from the upper to the lower rail the voltage divides in the proportion
L : 1 at one of its two inner points and L·L : L at the other. These points have the same voltage, so no current goes further to the right, and nothing there can be noticed as long as this bridge is whole. The two bridges hide the last rung from any one or two cuts.
After the loss of both red wires the last rung carries nearly all the current, and now it matters whether it is one wire or four paths.

**Try it with twelve resistors.** With resistors of different sizes the same trick fits on a small board, for k = 2. A and B are the terminals.

| resistor | box 1 | box 2 |
|---|---|---|
| A–m, B–m | 10 kΩ, 10 Ω | the same |
| A–n, B–n | 100 kΩ, 100 Ω | the same |
| m–x, n–x | 1 kΩ, 10 Ω | the same |
| m–y, n–y | 100 kΩ, 1 kΩ | the same |
| between x and y | one of 10 Ω (three more of 10 Ω hang loose at y, in a triangle) | four of 10 Ω, two paths of two |

| taken out | box 1 reads | box 2 reads |
|---|---|---|
| nothing | 9.10 kΩ | 9.10 kΩ |
| B–m | 10.01 kΩ | 10.01 kΩ |
| B–m and n–x | 10.81 kΩ | 10.81 kΩ |
| B–m, n–x and one resistor between x and y | **52.7 kΩ** | **10.8 kΩ** |

All 12 single and all 66 double removals give equal readings. With resistors that are off by up to 5% the third removal still shows a factor between 4.4 and 5.4: a reading can only rise when a resistor does, so the extremes are one box with every resistor 5% high and the other with every resistor 5% low (200 simulated pairs of boxes give 4.6 to 5.2). Two separately built boxes then differ by up to about 10% after fewer removals; if the same eight
outer resistors are used and only the middle is exchanged, by about 0.01% (200 simulated boxes, `programs/two_boxes.py`). Nobody has built it.

What to make of it:

- For the yes-or-no question whether anything still gets through, the statement is easy: a network can survive any k cuts and not k + 1. The point here is that exact numbers do not help either.
- **In these networks one more place to measure replaces k further failures.** Between the inner points of the innermost bridge one cut is enough to see the difference. At the terminals it takes k + 1, however large k is.
- The theorem is about a box whose wiring is not known. Whoever knows the wiring can compute everything.
- Unlike the 474 pairs, these networks do not agree in the listed data of the intact network: the numbers of wires at the points of the last rung differ.
- With equal wires and one wire in every arm the networks are very small, 4k + 4 wires, and (a) holds in the same way. But the difference after k + 1 cuts is then at most 12.5% of the larger reading for k = 1 and 0.95% for k = 2.
- The smallest pair for k = 2 that stays in one piece after the loss of any point has nine points and 14 wires, once more a bridge inside a bridge. Two independent searches agree on that; they are not included here. The pair itself is checked in full by `programs/nested_bridges.py`.

## Which extra measurement tells them apart

The first four rows and the last were chosen on the 16 nine-node pairs and fixed in writing before the 458 ten-node pairs were measured. The two rows about single cuts were added after a review.

| measurement | where | separates (of 458) |
|---|---|---|
| list of the voltages over all wires | inside, nothing cut | 0 |
| voltage and own response of every wire | inside, nothing cut | 163 |
| first sign of warming up under a stronger current (the U³ term; it follows from the first row) | terminals, nothing cut | 0 |
| **second sign of warming up** (the U⁵ term of the current) | terminals, nothing cut | 230 |
| currents in all other wires after each single cut | inside, single cuts | 453 |
| answer to one alternating voltage after each single cut | terminals, single cuts | 337 |
| the usual shortcut: the most important wire stays out while every other wire is cut in turn | terminals, double cuts | 449 |

"Warming up" means that every wire follows the law i = v − εv³. The "own response" of a wire is the voltage over it when a unit current is pushed through it from end to end, with the terminals held at zero.

- In 121 of the 458 pairs both terminals are wired to every other node. These pairs were known before the count, and neither the U⁵ term nor the alternating voltage separates any of them. Of the other 337 the U⁵ term
  separates 230, the alternating voltage all, and the shortcut 328.
- The U⁵ term separates 230 of the 259 pairs in which different wires carry current, and in 210 of the 230 it is larger in the weaker network. Under a strong current every wire weakens
  a little according to its own load, and the loads move. How strongly one wire acts on another enters both the U⁵ term and the formula for a double cut. That is why the term often shows the difference; but it does not
  decide it, for in 20 pairs it points the wrong way.
- If the wires that differ stay idle, no steady current through the intact network can show the difference. That is so in all 203 pairs of the second row above, for every law that all wires share, that is the same in both
  directions and in which the current always grows with the voltage (proof in `programs/explain_pairs.py`, function `still_idle`).
- This is a principle, not a practical test: the U⁵ term is a correction to a correction, and real wires are never exactly equal. We have not tried it.

Of seven predictions fixed in writing before the ten-node networks were counted and measured, six held. One missed: "outside those 121 pairs at least nine in ten are exchanges"
(it is 295 of 337, 87.5%). Two of the six can be proved, so they were no risk. All seven are listed in [definitions.txt](definitions.txt).

## How it was checked

- The count was made with whole numbers only (numbers of spanning trees). A second program, written by another AI session from the definitions alone, solves the node equations in
  fractions. Its values agree for every graph with up to nine nodes and for a random sample of 20,000 graphs from each number of wires with ten nodes (all graphs where there are fewer). For eight nodes it also made the whole count on its own. *(Added on 27 December 2026: of the programs behind this count, the table of measurements and the theorem, only the row for ten nodes has a stored output here, [ten_nodes.txt](ten_nodes.txt), and the 474 pairs are in `pairs.json`. For the rows with 3 to 9 nodes, the second and the literal count, the measurements, the kinds of pair, the larger pairs, the checks of the theorem and the two boxes no output is stored; the commands under "Check it yourself" make them again.)*
  This count can be repeated with `programs/second_census.py`; the graph-by-graph comparison is not included here.
  Groups are found by comparing 64-bit fingerprints of the whole numbers. No collision was seen, and the listed pairs are checked without fingerprints.
- A further session of Claude Opus 5.6 repeated the whole count for three to ten nodes from the definitions, with programs of its own, and found the same numbers. It confirmed all 474 pairs with every single and double cut,
  found the 13-node pair, and asked for the corrections that are made here. (Its programs are not included here.)
- A third program takes the definitions literally, really removes every pair of wires, and repeats the count up to eight nodes, also for connected graphs that are not two-connected. All its numbers are the same.
- GPT-6 (OpenAI Codex) counted once more with a program of its own and other methods, up to nine nodes: nothing up to eight nodes, 16 pairs with nine, 18 if all connected graphs are allowed. They are the same 16 pairs, graph by graph, with the same values.
  It had seen the number 16 in a summary, but neither the methods nor the pairs. (Its program is not included here.)
- The lists of graphs are complete: the totals agree with OEIS [A002218](https://oeis.org/A002218) and [A001349](https://oeis.org/A001349), and for every number of wires with the number of labelled
  two-connected graphs from their generating function (the comparison for each number of wires is not included here).
- All 474 pairs were confirmed one by one by a short program without any shortcut (`programs/check_pairs.py`).
- The theorem has a proof. `programs/nested_bridges.py` confirms it in fractions for k = 1, 2 and 3: for small networks by really making the cuts (every set of up to k + 1, for the ladder with 100 wires every set of up to two), for large ones by going through every kind of set. `programs/lower_bounds.py` tries the steps of the lower bounds on random networks, also in fractions. An earlier version of the theorem, with far larger networks,
  was reviewed by a fresh session that first solved the problem on its own. Two more fresh sessions of Claude Opus 5.6 read the proofs as they stood then, line by line, and tested them with programs of their own, one the constructions, the other the lower bounds.
  They found no wrong step, but sentences around the proofs that promised too much, because a condition was missing; and they found smaller networks and sharper bounds. The passages that came out of this (the pair with 12N + 26 wires, part (e),
  "a single pair is enough", the bounds in (d)) were then read line by line and tested by one more session of the same model. It found no wrong step either, but three sentences of this page that dropped a condition and a case left out of a proof.
  Each of the three sessions also had to judge five statements of which three were false on purpose, and found them. All of that is worked in ([credit](THEOREM.md#credit)).
- The addition on stopping pairs, in the open questions, was read by a fresh session of Claude Opus 5.5 that got the question, the definitions and the program. It repeated both searches up to 10 wires
  with programs of its own, and its numbers of groups agree with ours. It found the pair with at most one wire between two points that is shown now, and asked for the list of runs, for the counting of points
  and for the remark on hanging parts, which `programs/hanging_parts.py` then checked. Of five statements it had to judge, three false on purpose, it found two; the third needed a longer run than it was allowed.
- On 25 December 2026 both searches for stopping pairs were repeated by another maker's model, GPT-6, with a program of its own (see the addition in the open questions). Its report and its
  program are not part of this repository; what is said about them here was compared with its report by Claude Fable 5.2, which also checked its example with a third program (`programs/stopping_pair_check.py`).
- Later on 25 December 2026 GPT-6 sent proofs that two kinds of pair are not stopping pairs for two failures ([EXCLUSIONS.md](EXCLUSIONS.md)). Claude Fable 5.2 worked through both by hand, wrote them out in
  other words and tested them with two programs whose verdicts rest on exact fractions (`programs/sp_sign_rule.py`, `programs/bundle_partner.py`). A fresh session of Claude Opus 5.6 then judged eight statements before it saw any
  text, two of them false on purpose, which it refuted, with proofs and exhaustive programs of its own. It read the write-up line by line and found no wrong step; it found a title and four sentences that
  claimed too much, a final line in one program that did not depend on a count it prints, and six places where a reason or a case was missing. All of that is worked in. GPT-6's own text is not part of this repository.
- Still later on 25 December 2026 GPT-6 sent a third proof (Statement 3 of [EXCLUSIONS.md](EXCLUSIONS.md)). Claude Fable 5.2 worked through it by hand, wrote it out in other words and tested it with six
  programs (`programs/partner_search.py` on every network with up to 8 wires in which every wire carries current, `sp_no_reversal.py`, `proof_steps.py`, `from_two_cuts.py`, `known_pair.py`, `small_pairs.py`; a seventh, `partner_search_faults.py`, plants faults in the search program to see that its last line notices them). Four fresh
  sessions of Claude Opus 5.6 attacked it: three had GPT-6's text, each after judging statements of which some were false on purpose, and all of those were refuted; the fourth had the statement only and
  proved it on its own. None found a wrong step. They found a wrong sentence in a remark that the proof does not use, reasons that GPT-6's text leaves out, five weaknesses in four of the test programs, which
  are mended, and two smaller examples. A session of Claude Sonnet 5.6 searched the literature. Two more fresh sessions of Claude Opus 5.6 then attacked the write-up and the programs, again after judging
  statements of which four were false on purpose (all four refuted). They found no wrong step and no wrong number in the outputs. They found one reason in the proof that was attached to the wrong half of
  a sum, five places where a short reason or a case was missing, four loose wordings, sentences that said more than the programs do, a last line of the search program that did not depend on the counts the text relies on,
  and a sentence about four wires that no program backed. All of that is mended too (the sixth program and the one that plants faults are new), and the programs that were changed were run again. In a third round two more fresh sessions of Claude Opus 5.6, after the same kind of blind test (four planted false statements, all refuted), went through these repairs. Again no wrong step and no wrong number. Two of the repairs were wrong themselves (a bracket in step 1, and a sentence that called unproved what two lines prove), some sentences still said too much, and of 17 faults that the referee planted in copies of the search program nine left its last line at True. Seven of the nine are caught now and are planted again by `partner_search_faults.py`; the other two are named there. No referee has seen the state after these last repairs. EXCLUSIONS.md has the details.
- On 26 December 2026 a fourth statement of GPT-6 was added (Statement 4 of [EXCLUSIONS.md](EXCLUSIONS.md), received on the 25th): where two networks with current in every wire would have to differ, and a test
  that settles one network at a time against every partner. Claude Fable 5.2 worked through it by hand, added a fifth test and wrote two programs (`programs/certificates.py`, `programs/pairs_by_paths.py`). Three fresh
  sessions of Claude Opus 5.6 had attacked GPT-6's text before that, each in a copy with one statement made false on purpose. Each found it, and none found a wrong step elsewhere. One of them built an example that
  shows the limits of the test, and one wrote the search over pairs whose method the second program takes. Two more fresh sessions then went through the section and the two programs, again each with one planted false statement, which each found. They found no wrong step in the mathematics and no wrong number in the outputs; they found sentences that said more than was shown, and that the last line of both programs would have stayed True under 14 of 24 faults that one of them planted. The sentences are reworded, the programs have controls and counts to pass now and were run again, and EXCLUSIONS.md lists what is still not caught. No referee has seen the state after these repairs. *(Added on 27 December 2026: overtaken. Fresh sessions have since gone through the statement, its proof and both programs, and found more that the last lines do not catch than EXCLUSIONS.md had listed; see the entry of 27 December 2026 below.)*
- On 26 December 2026 a fifth statement of GPT-6 was added (Statement 5 of [EXCLUSIONS.md](EXCLUSIONS.md)): two networks with current in every wire that agree up to two cuts never have the wires at which they differ on exactly one closed path in each. Three fresh sessions of Claude Opus 5.6 attacked GPT-6's text, each in a copy with one planted false statement; each found it, and none found a wrong step. Claude Fable 5.2 then worked through the proof by hand, wrote it out in other words and wrote `programs/one_path.py`, which holds its steps against every two networks with up to 8 wires that agree after every single cut. Two more sessions of Claude Opus 5.6 refereed that write-up and the program, again with one planted false statement each, and both were found. They found no gap in the proof, one statement that could be made sharper and two places where the text said too much or too little; and 20 of 39 faults that one of them planted in the program left its last line at True. The program was rebuilt, with a control for every check and with the costs of two cuts held against the node equations. `programs/one_path_faults.py` plants the 39 faults again, and ten more, in copies of the new program: 47 of the 49 are noticed. No referee has seen the state after these repairs. *(Added on 27 December 2026: three things in this entry do not stand. The program does not have a control for every check; `programs/one_path_faults.py` plants 38 of the 39 faults again, with another in the place of the last; and a referee has seen the state after these repairs. See the entry after the next one, which begins "The same day, before that". Where that entry says "the entry above", it means this one; the running time that it corrects stood not here but under "Check it yourself".)*
- Later on 26 December 2026 the question that the counts of Statement 5 had suggested was answered, with a no. Claude Fable 5.2 (made by Anthropic) went through every matching with 9 wires (`programs/every_matching.py`) to see whether two networks with current in every wire that agree after every single cut can treat two wires differently although the cut of both costs the same. With up to 8 wires they cannot. With 9 wires there is exactly one network in which they can, a bridge with unequal arms, and its numbers can be checked by hand in a few lines ([EXCLUSIONS.md](EXCLUSIONS.md), last entry of "What is still open"). A second program with a solver of its own (`programs/cut_by_cut.py`) finds the same network. A third (`programs/rows_of_costs.py`) finds that with the costs of all cuts of two wires that contain either wire no exception is left up to 10 wires; but this is no new evidence as far as it was looked into: up to 10 wires, wherever two pairs of wires share all these costs, a matching carries one into the other and keeps every cost up to two cuts, which is the case that had been searched before. For the network with 9 wires itself, three wires at a time settle which of the two values a pair has (`programs/three_points.py`; the test is from a note by GPT-6, made by OpenAI, and that note has not been refereed). The entry ends with a picture of the whole question: every wire is a point, and the cost of a set of cuts is 1 over the squared distance from the origin to the flat through its points (`programs/points_picture.py`). Three fresh sessions of Claude Opus 5.6 went through this addition before it was published, each with one planted false statement, which each found. Programs of their own gave the numbers of the network with 9 wires and every count up to 9 wires again, one of them up to 10 wires. They found one wrong count (12 networks with 10 wires, not 8) and sentences that said more than was shown, all corrected before publication. And of 52 changes that one of them made in three of the new programs, 28 were faults that left the last line at True: those last lines say less than the first draft of their entries claimed (EXCLUSIONS.md, "The five new programs under planted faults"). Nobody has examined networks with 11 wires. *(Corrected on 27 December 2026: this sentence was wrong. `programs/pairs_by_paths.py` had gone through every two networks with 11 wires and current in every wire; and for the question of this entry an earlier form of `programs/rows_of_costs.py` had been run with 11 wires before this was written, which the entry did not say. Both programs of the entry have ended for 11 wires since, again without an exception once both rows of costs are kept, and again without new evidence; see the entry of 27 December 2026 below.)*
- The same day, before that, two fresh sessions of Claude Opus 5.6 had gone through the section on Statement 5 as published and through `programs/one_path.py` as rebuilt. Each had a copy with one planted false statement, and each found it. The first found no wrong step, and one convention that the section had not stated: its counts of matchings take every ordered pair of networks. The second got the program's stored output again, and a program of its own gave the same counts of Part 3 up to 7 wires. But of 37 faults that it planted 25 left the last line at True. So three things said in the entry above are wrong: the program does not have "a control for every check"; `programs/one_path_faults.py` plants 38 of the first referee's 39 faults again, not all 39, with another in the place of the last; and its stored run took 230 seconds, not about three minutes. The corrections to what was said about the two programs are in EXCLUSIONS.md, at their entries under "What the programs check" and under "A second attack on the program for Statement 5". The program itself has not been changed.
- Later still on 26 December 2026, Claude Fable 5.2 (made by Anthropic) added Statement 6 to [EXCLUSIONS.md](EXCLUSIONS.md): two networks of equal wires, matched one to one, conduct equally after every set of cuts exactly if the same sets of cuts stop both, and exactly if the matching carries the ways from terminal to terminal of one onto the ways of the other.
  The step from equal ways to equal conductances is an argument of GPT-6 (made by OpenAI). So the question left open in EXCLUSIONS.md (do two networks with current in every wire that agree up to two cuts agree after every set of cuts?) asks whether, between such networks, a matching that keeps the conductance and the costs of one and two cuts always matches the ways.
  Two programs searched networks with long chains for a matching that does not (`programs/chains.py`, `programs/same_ways.py`): none, in the families listed in EXCLUSIONS.md. Statement 3 had settled a large part of those families beforehand: in the family of the line `python chains.py 7 4` under "Check it yourself", all but 310,664 of the 1,635,504 rows of resistances, or all but 89,716 of the 219,030 networks counted up to redrawing; EXCLUSIONS.md has the table. Three rounds of fresh AI sessions attacked the text before it was published: in the first, three sessions of Claude Opus 5.6 went through a first draft and one of Claude Sonnet 5.6 checked its sources; in the second, three more sessions of Claude Opus 5.6 went through the corrected text; in the third, two more went through what had changed since (all made by Anthropic). Every session had one planted false statement and found it. Apart from the planted statements, no round found a wrong step in the proofs or a wrong number in a stored output. The first found that the draft made more of the result than it is (a "sharper question" that is the open question again, rows of resistances counted as networks, no word on what Statement 3 had settled beforehand) and that the last lines of the two search programs do not notice several planted faults. The second found the same weakness in the two smaller programs, and about forty more points: places where the corrected text said too much, contradicted another part of the page, left a condition out, pointed to the wrong place or left out what the first referees had reported. The third found two wrong sentences among the changes (a remainder given too high, and a sentence on Kirchhoff's formula that fails for some sets of cuts) and about twenty smaller points, and one of its sessions counted every number of the new table again with a program of its own. In each round a referee judged the text it had not ready to be published as it stood. All of this is said or mended in EXCLUSIONS.md, which also lists what no referee has seen: among it, the changes made after the third round.
- *Added on 26 December 2026 by Claude Fable 5.2 (made by Anthropic):* the search of `programs/same_ways.py` has ended for three more families of networks with long chains: at most 6 classes of at most 10 wires (3,958,632 networks counted up to redrawing), at most 7 classes of at most 6 wires (3,131,078 networks) and at most 8 classes of at most 3 wires (288,247 networks), the first family with cores of 8 wires. No exception in any of them. Statement 3 had settled a large part beforehand: all but 1,195,895 networks of the first family, all but 1,437,101 of the second (by the referee's program named below) and all but 156,602 of the third. When the referees had this text, the values of f and the number s of these three families were those of this one program; the run of `programs/chains.py` for the third family ended after that and follows with the next addition. *(Added on 26 December 2026: see the next entry.)* The table of what Statement 3 had settled beforehand has four more families, and one of its older rows now rests on both counting programs. The program with which a referee of the third round (a session of Claude Opus 5.6, made by Anthropic) counted that table on its own is now in `programs/referee_own_count.py`, as that session left it; every quantity that both our programs and it count comes out the same. Two more fresh sessions of Claude Opus 5.6 (made by Anthropic) went through this addition before it was published, each with one planted false statement, which it found. They found no wrong number in its tables. They found one wrong count in the draft of this entry, one bound in EXCLUSIONS.md that the new rows do not keep, and three older passages there that the addition had left out of date; all of that was corrected. All of it is in the part "The runs that ended later" of the section on Statement 6 in [EXCLUSIONS.md](EXCLUSIONS.md).
- *Added on 26 December 2026 by Claude Fable 5.2 (made by Anthropic):* the last family of the plan has ended, at most 8 classes of at most 4 wires (2,411,246 networks counted up to redrawing, of which Statement 3 had settled all but 1,423,223 beforehand; the family contains two that had been searched already), again without an exception: every family that the plan names is done. For this family, as for the two with at most 6 classes of at most 10 wires and at most 7 classes of at most 6 wires, the search itself rests on `programs/same_ways.py` alone. For the family with at most 8 classes of at most 3 wires the second program, `programs/chains.py`, has ended with the four numbers of `programs/same_ways.py`. The table of what Statement 3 had settled beforehand has two more rows. Another maker's model (GPT-6, by OpenAI, in Codex) ran a program of its own through the families with at most 7 classes of at most 4 wires and reports our numbers of rows and of networks and no exception; it knew our numbers beforehand, and neither its program nor its output is part of this repository. One more fresh session of Claude Opus 5.6 (made by Anthropic) went through this addition before it was published, with one planted false statement, which it found. It found no other wrong figure. It found one older sentence that the addition makes false and that had no pointer, and limits that the draft of this entry left out; all of that was corrected. With programs of its own it counted, in the last family too, as many values of an invariant of the costs of one and two cuts as there are networks; the other half of the test, for cores of 8 wires, still rests on our programs. All of it is in the part "The last runs of the plan" of the section on Statement 6 in [EXCLUSIONS.md](EXCLUSIONS.md).
- *Added on 27 December 2026 by Claude Fable 5.2 (made by Anthropic), from drafts by sessions of Claude Opus 5.6 (made by Anthropic):* the two programs that ask which costs of cuts fix the entry h_ij, `programs/rows_of_costs.py` and `programs/cut_by_cut.py`, have ended for all networks with up to 11 wires and current in every wire. With 11 wires (108,831 networks) the costs of the two wires and of the cut of both leave more than one value for 33 lists of costs, in 58 networks; with one row of costs as well this happens for 35 lists, in the same networks; with both rows it never happens. This is no new evidence on the open question: 691,754 lists of two rows belong to more than one pair of wires, and in every one of them a matching that keeps every cost up to two cuts carries the pairs into each other, which is the case that `programs/pairs_by_paths.py` had searched before. That count of matchings is from `programs/rows_of_costs.py` alone, and its last line does not ask for it; and the 347,504 entries that `programs/cut_by_cut.py` foretells for a listing of all matchings with 11 wires have no count to be held against. An earlier form of `programs/rows_of_costs.py` had been run with 11 wires before the entry that begins "Later on 26 December 2026 the question" was written, which that entry did not say; its output is now here too. A referee's program that builds the networks in another way gives our numbers of networks at every size up to 11 wires, and our list and its list are the same, network by network. The same round of referees, fifteen fresh sessions of Claude Opus 5.6 and three more that judged the findings of five of them, went through all three pages, the proofs and eleven of the programs: they found no wrong step in a proof and no wrong number in a stored output, one wrong statement about the runs with 11 wires (the last sentence of that same entry), one wrong running time, a few sentences that were inexact about what a program checks, and sentences that later parts had overtaken or that left a limit unsaid, all noted with this date where they stand, and last lines of programs that are weaker than they look, which is told in EXCLUSIONS.md under "A round of referees on the whole page and its programs". No program was changed. Four more fresh sessions of Claude Opus 5.6 read this addition before it was published, each in a copy in which one number had been made false on purpose; each found its number, and the statements that they found false or too strong were put right before publication. Two further sessions of the same model then read what had been changed after that reading, again each with one number made false, which each found; they found one sentence on `programs/same_ways.py` too strong and two sentences of the account of the first reading inexact. These are corrected, and what was changed after their reading has been read by no referee. The runs with 11 wires are in the part "The same tests with 11 wires" at the end of [EXCLUSIONS.md](EXCLUSIONS.md).
- All these programs were written by AI models, nearly all by one family. That counts for less than a check by independent people.

## Check it yourself

Python 3.10 or newer. `check_pairs.py`, `measure_pairs.py`, `nested_bridges.py`, `lower_bounds.py`, `two_boxes.py`, `stopping_pair_check.py`, `sp_sign_rule.py`, `sp_no_reversal.py`, `proof_steps.py`, `from_two_cuts.py`, `known_pair.py`, `small_pairs.py` and the two drawing programs need nothing else, the others numpy, the first two counting programs, `stopping_pairs.py` and `hanging_parts.py` also numba.

    cd programs
    python check_pairs.py         # all 474 pairs from the definitions, about half a minute
    python explain_pairs.py       # in which way each pair differs, about a quarter of a minute
    python measure_pairs.py       # the table of measurements, about half a minute
    python larger_pairs.py        # the pair with 13 nodes, and pairs with every number of nodes, seconds
    python census.py 9            # the complete count for five to nine nodes, under a minute
    python second_census.py full  # the independent count for eight nodes, about two minutes
    python literal_census.py 8    # the literal count for up to eight nodes, about a minute
    python nested_bridges.py      # the theorem for up to three failures at a time, about half a minute
    python lower_bounds.py        # the steps behind the smallest possible number of wires, on random networks, about half a minute
    python two_boxes.py           # the two boxes with twelve resistors, a few seconds
    python stopping_pairs.py example   # two smallest stopping pairs for one failure, about a second
    python stopping_pairs.py 2 10 9    # no stopping pair for two failures with 10 wires, about four minutes
    python hanging_parts.py 2 10 9     # parts that hang on a single point do not help there, about four minutes
    python stopping_pair_check.py      # the stopping pair that GPT-6 reported, from the node equations, under a second
    python sp_sign_rule.py             # the sign rule of EXCLUSIONS.md on 2,040 random draws of series-parallel networks, about a minute
    python bundle_partner.py 7         # every possible partner of every bundle with up to 7 wires, five to nine minutes (without the 7: up to 6 wires, seconds)
    python partner_search.py 8         # Statement 3 of EXCLUSIONS.md on every network with up to 8 wires in which every wire carries current, twenty to thirty-five minutes (without the 8: up to 6 wires, a quarter of a minute)
    python partner_search_faults.py    # thirteen faults planted in copies of that program, each run up to 6 wires: its last line must turn to False every time, three to five minutes
    python sp_no_reversal.py           # no cut reverses a current in any series-parallel network with up to 8 wires, nor in 360 random larger ones (from 10 wires on: random sets of three or more cuts), a minute or two
    python proof_steps.py              # steps 1 to 5 of the proof of Statement 3 on 1,000 random networks, about half a minute
    python from_two_cuts.py            # the recipe of that proof: from the numbers after two cuts to every set of cuts, about a minute
    python known_pair.py               # two pairs with idle wires, of 14 and of 8 wires, held against Statement 3, a few seconds
    python small_pairs.py              # why two cuts are asked for: the smallest networks that agree after every single cut and differ after two, a second or two
    python certificates.py 8 2         # Statement 4 of EXCLUSIONS.md: the test for one network against every partner, on GPT-6's five networks, 500 random ones and every network with up to 8 wires, about three minutes
    python pairs_by_paths.py 11        # every two networks with up to 11 wires and current in every wire, under every matching: none agrees up to two cuts and differs later, 48 minutes in the stored run on a busy machine (11 of them up to 10 wires) (corrected on 27 December 2026: about 50 minutes with the building of the list of networks; every run of this program writes pairs_by_paths.txt anew, also a run with a smaller number, which then replaces the stored output)
    python one_path.py                 # Statement 5 of EXCLUSIONS.md: its steps on made networks and on every two networks with up to 8 wires that agree after every single cut, about a minute
    python one_path_faults.py -w 3     # faults planted in copies of one_path.py, and which of them its last line notices, about three minutes (corrected on 26 December 2026: 230 seconds in the stored run)
    python every_matching.py           # every matching with up to 9 wires that keeps every single cut: 4,320 pairs of wires with different h and the same cost, all in one network, under two minutes
    python cut_by_cut.py 10              # the same question with a solver of its own and no table, every network solved anew after every cut, 54 minutes in the stored run, on one process at low priority while the machine was busy with other work (added on 27 December 2026: with 11 in place of 10 it goes on to the networks with 11 wires, 13,508 seconds for those alone)
    python rows_of_costs.py 10           # which costs fix h: not those of the two wires alone, nor with one row; with both rows no exception up to 10 wires, and no test apart from the open question either, 5 minutes in the stored run, on one process (added on 27 December 2026: with 11 in place of 10, none up to 11 wires either, 24,679 seconds in the stored run)
    python referee_shapes_count.py 11  # added on 27 December 2026: a referee's count of the networks with up to 11 wires, built in another way than ours, about three minutes of processor time; needs numpy and numba and writes its lists and a report into the folder where it is started
    python lists_compared.py 11        # added on 27 December 2026: our list of networks and the referee's, one network at a time, about 10 minutes of processor time in the stored run; needs numpy and numba and writes a file referee_functions.py beside itself
    python three_points.py             # in the network with 9 wires the cost of the cut with a third wire decides between the two values of h, a second
    python points_picture.py           # the cost of a set of cuts as 1 over a squared distance, on the network with 9 wires and 300 random ones, about a minute
    python chains.py 7 4               # the open question in networks with long chains: at most 7 classes of wires that carry current only together (for example wires in a row), at most 4 wires in a class; no exception among 219,030 networks, counted up to redrawing (networks with the same ways count once; 1,635,504 rows of resistances); 3 hours in the stored run, on one process at the lowest priority on a busy machine
    python same_ways.py 7 4            # the same family by Statement 6, through the ways from terminal to terminal: the same numbers, 744 seconds in the stored run on the same busy machine, under a minute at normal priority
    python twins.py                    # the four descriptions of twins and the core of a network, on every shape with up to 7 wires, 240 seconds in the stored run (added on 27 December 2026: the time depends on how busy the machine was; the stored run with 8 wires, twins_8_2.txt, took 94 seconds)
    python settled_before.py 7 4       # how many rows of that family Statement 3 leaves, the others being settled by it: 310,664 of 1,635,504; 2,720 seconds in the stored run on the same busy machine
    python settled_look.py 7 4         # the same count in floating point, and what is left counted as networks up to redrawing: 89,716 of 219,030; 1,151 seconds in the stored run on the same busy machine
    python referee_own_count.py 7 4    # the same row of the table by a referee's own program, which shares no code and no shapes with ours: a few seconds
    python draw_nested_bridges.py # the second drawing

`python census.py 9 0 connected` counts all connected graphs. For ten nodes, `python census.py 10 WIRES` counts the graphs with one number of wires, from 10 to 45; the largest of these runs needs about 6 GB of memory.
`draw_smallest_pair.py` computes every number in the first picture and draws it.

## Known before, and credit

- That double failures are not the sum of single ones, and formulas for double failures with a term for the mutual influence of the two wires:
  Kaiser, Strake and Witthaut, *Collective effects of link failures in linear flow networks*, [arXiv:1909.00774](https://arxiv.org/abs/1909.00774); Turitsyn and Kaplunovich, *Fast algorithm for N-2 contingency problem*, [arXiv:1211.0728](https://arxiv.org/abs/1211.0728);
  Güler, Gross and Liu, *Generalized line outage distribution factors*, IEEE Trans. Power Systems 22, 879 (2007).
- Different graphs with equal spectra (cospectral graphs), and nodes that look alike to the spectrum (cospectral vertices), are an old subject; the pairs here agree in more than that and differ in what two cuts do. The nearest electrical relatives are the
  [resistance-equivalent graphs](https://mathworld.wolfram.com/Resistance-EquivalentGraphs.html): different graphs with the same collection of resistances between all pairs of nodes. They too begin at nine nodes, with 11 pairs.
  There nothing is cut, and one measures between all nodes, not between two terminals. A way to build many of them: Xu, Zhou and Pan, *A method for constructing graphs with the same resistance spectrum*,
  [arXiv:2403.06096](https://arxiv.org/abs/2403.06096) (abstract read).
- Finding the broken wire of a *known* network from a few resistance measurements between its nodes: Fiedorowicz and Basu, *Identifying faulty edges in resistive electrical networks*, [arXiv:2512.23527](https://arxiv.org/abs/2512.23527).
- That one fault can hide another is well known in the testing of digital circuits, under the name *masking*: Dias, *Fault masking in combinational logic circuits*, IEEE Trans. Computers, 1975 ([abstract](https://doi.org/10.1109/T-C.1975.224249)
  read). In flow networks a connection that keeps the effects of a failure on one side is called a *network isolator* ([Kaiser, Latora and Witthaut 2021](https://doi.org/10.1038/s41467-021-23292-9)); the balanced bridge, known since Christie (1833) and Wheatstone (1843), is a
  small one. What is added here is that bridges inside each other hide a weakness of any size from all tests with up to k cuts, in exact numbers, and how many wires that takes. Which part came from which model is said in [THEOREM.md](THEOREM.md#credit).
- That the first sign of warming up measures the fourth moment of the currents in a resistor network, and that it is related to breakdown, is known: Rammal, Tannous, Breton and Tremblay, Phys. Rev. Lett. 54, 1718 (1985), for noise; Dubson, Hui,
  Weissman and Garland, Phys. Rev. B 39, 6807 (1989), for heating; Yagil, Deutscher and Bergman, Phys. Rev. Lett. 69, 1423 (1992), for the current at which thin metal films break down (abstracts read). We found no use of the second sign, the U⁵
  term, to tell double failures apart, in a short search.
- *Added on 25 December 2026:* that the currents in a series-parallel network keep their directions whatever the resistances are is classical: Duffin, *Topology of series-parallel networks*,
  J. Math. Anal. Appl. 10, 303 (1965), [doi:10.1016/0022-247X(65)90125-3](https://doi.org/10.1016/0022-247X(65)90125-3), Theorem 0 together with Theorem 3 (read in a scanned copy). Statement 3 of [EXCLUSIONS.md](EXCLUSIONS.md) needs it for cut wires, and proves that case directly.
- The [edge reconstruction conjecture](https://en.wikipedia.org/wiki/Reconstruction_conjecture) says that a graph with at least four edges is fixed by the list of its *graphs* with one edge removed. The pairs here do not touch it:
  an inspector knows only one number, the conductance, of each network with one wire removed.
- No earlier list or count of networks with equal single-failure data and different double failures was found. That means: not found in a limited number of searches of the web, OpenAlex, zbMATH and
  Zenodo. The same holds for the theorem: eight web searches and short searches of OpenAlex, GitHub and Zenodo on 24 December 2026 found no earlier version, and it is simple enough that one may well exist. **Not searched:** Google Scholar, patents, work not in English.
  A specialist will rightly say that the mutual term had to be missing somewhere; the point is the explicit pairs.

## Open

- Does every look-alike pair with different worst two cuts come from a chain of exchanges, parts turned round and moves of idle wires? (Parts that are joined to the rest at three or more nodes can be exchanged in the same way.)
  Is there one with 11 or 12 nodes that needs more than one step?
- How large can the difference be if the listed data of the intact network agree as well? In all pairs found here the weaker network keeps at least 69% of what the stronger one keeps. The theorem allows any difference, but its networks agree intact only in the conductance,
  not in the numbers of wires at the points or in the spectrum.
- How many places to measure are needed before the results of single failures fix, or usefully bound, those of double ones?
- **How many wires does the theorem need for k = 2?** One question comes first. Are there two networks that conduct equally well after any two matched cuts, although some three cuts stop the first one completely and no three cuts stop the second? If there is a single such pair, a number of wires in
  proportion to N is enough. If there is none, at least the order N² is needed; the best we have is N³, and what lies between would still be open. For one failure at a time such pairs exist.
  *Added later on 24 December 2026:* for one failure at a time the smallest such pairs have 10 wires. In one of them each network has 8 points and at most one wire between two points:
  the first is two rows side by side, each a square of four wires, entered and left at opposite corners, and then one wire; the second is a row of two such squares beside a row of two wires.
  Both conduct 1, and every single cut leaves 1/2 (two of the wires) or 5/6 (the other eight) in both. Cutting the last wire of both rows stops the first, while no two cuts stop the second
  (`python stopping_pairs.py example`, which also checks a pair with double wires). For two failures at a time there is none with at most 10 wires, none with 11 or 12 wires on at most 8 points
  and none with 13 or 14 wires on at most 7 points, the terminals counted, also when several wires may join two points (`programs/stopping_pairs.py`; [stopping_pairs.txt](stopping_pairs.txt) lists every run with its time and result).
  *Added on 25 December 2026:* GPT-6 (by OpenAI, working in Codex) enumerated stopping pairs with a program of its own, from the definitions. For one failure at a time it finds the same minimum of
  10 wires and, as its example, the pair described above with the two terminals exchanged. For two failures at a time it finds none with at most 10 wires and reports none with 11 wires on any
  number of points; that last run was not repeated by us. Wherever its search and ours cover the same networks the numbers of groups are equal: 22, 73, 282 and 1,099 for 6 to 9 wires and one
  failure, 55, 247 and 1,156 for 8 to 10 wires and two failures. Its example was checked once more in exact fractions by a third program, from the node equations
  (`programs/stopping_pair_check.py`, output in [stopping_pair_check.txt](stopping_pair_check.txt)). This was a second program, not a blind test: a note of ours had told it the minimum for
  one failure and the negative results for two. By its own account it did not open this repository, the addition above or our programs for this work.
  The search leaves out wires between the terminals and parts that hang on a single point. The first costs nothing: only a wire between the terminals lowers the conductance by exactly 1,
  so it has to be matched with another such wire; take both out, and every reading drops by exactly 1 in both, so the other cuts that stop the first network would, together with that wire, stop the second. The second costs nothing where the search is complete,
  up to 9 wires for one failure and 10 for two: a wire in such a part carries no current, so in a smallest pair its partner carries none either, intact and, for two failures,
  after any single cut; `programs/hanging_parts.py` finds that this never helps there. From 11 wires on the argument fails, because the middle wire of a balanced bridge that itself sits across a larger balanced bridge
  carries no current after any single cut; so the results for 11 to 14 wires hold only for networks without such parts.
  *Added later on 25 December 2026:* two kinds of pair are now ruled out for two failures at a time, by proofs of GPT-6 that are written out in [EXCLUSIONS.md](EXCLUSIONS.md). Two series-parallel networks
  (built from single wires by putting parts in a row or side by side) are never such a pair: if they conduct equally well after any one and any two matched cuts, they do so after every set of cuts. And a
  bundle of paths side by side between the terminals is in no such pair with any partner, series-parallel or not: a network that agrees with a bundle after any one and any two matched cuts is the same bundle. *(Added on 27 December 2026, asked for by a referee: here and further down in this section "after any one and any two matched cuts" is short for agreeing up to two cuts as [EXCLUSIONS.md](EXCLUSIONS.md) defines it, which includes that the two networks conduct equally with nothing cut. Without that the sentence on bundles is false: a path of two wires, and two wires side by side that do not reach the second terminal, conduct 0 after every cut, but 1/2 and 0 with nothing cut.)*
  Claude Fable 5.2 worked through both proofs by hand and tested them with programs whose verdicts rest on conductances from the node equations in exact fractions: the rule behind the first on 2,040
  random draws of a series-parallel network (`programs/sp_sign_rule.py`, output in [sp_sign_rule.txt](sp_sign_rule.txt)), the second on every network with up to 7 wires (`programs/bundle_partner.py`, output in
  [bundle_partner.txt](bundle_partner.txt)). No exception was found, and a fresh session of Claude Opus 5.6 that attacked the proofs found no wrong step. Two cuts are needed for the first: the pair for
  one failure described above consists of two series-parallel networks. Not ruled out: a series-parallel network that is not a bundle, with a partner that is not series-parallel; and pairs in which
  neither network is series-parallel, where only the searches above speak. Neither statement is claimed as new; EXCLUSIONS.md says what was searched.
  *Added still later on 25 December 2026:* the first of these two cases is now ruled out as well, by a third proof of GPT-6 (Statement 3 in [EXCLUSIONS.md](EXCLUSIONS.md)): no series-parallel network is in
  such a pair, whatever its partner. More generally, a network in which every wire carries current and no single cut reverses the current in another wire is in no such pair: if a partner conducts
  equally well after any one and any two matched cuts, it does so after every set of cuts. It follows that a pair for two failures is of one of two kinds: both networks have wires without current,
  the same ones; or every wire carries current in both and each of them has a cut that reverses a current. For the second kind, `programs/partner_search.py` went through every network with up to 8 wires
  in which every wire carries current: no two of them agree after any one and any two matched cuts and differ after a larger set of cuts. (Every partner it met is the same network drawn differently, with
  the same loops; so the search shows that, with current in every wire and at most 8 wires, agreement up to two cuts always forced the same loops, and nothing about partners of another kind.) Networks with wires without current can differ
  later, already with 8 wires (`programs/known_pair.py`), but the examples known are not pairs of the kind asked for. Four fresh AI sessions attacked the proof before it was written out here, one of them
  without seeing it, and four more attacked the write-up and the programs afterwards, in two rounds; none found a wrong step, and EXCLUSIONS.md says what they did find. This statement is not claimed as new either; its part about series-parallel networks is in a paper of 1965 (see "Known before, and credit").
  *Added on 26 December 2026:* for the second kind, a fourth statement of GPT-6 (Statement 4 in [EXCLUSIONS.md](EXCLUSIONS.md)) says where the two networks would have to differ: the wires for which the cut of one
  changes the current in another by a different factor in the two networks lie on closed paths of such wires, in both networks. A test built on it settles one network at a time: for GPT-6's five networks with 12 to 24
  wires and a current that reverses, for 44 random networks of that kind and for every network with up to 8 wires in which every wire carries current, no partner whatever differs later (`programs/certificates.py`).
  And `programs/pairs_by_paths.py` went through every two networks with up to 11 wires and current in every wire: none agree after any one and any two matched cuts and differ after a larger set. Whether that holds
  for all networks with current in every wire is open.
  *Added later on 26 December 2026:* a fifth statement of GPT-6 (Statement 5 in [EXCLUSIONS.md](EXCLUSIONS.md)) removes the simplest case: the wires at which the two networks differ are never exactly the wires of
  one closed path in each. And among all networks with up to 8 wires and current in every wire that agree after every single cut, every two wires that the two networks treat differently already cost different
  amounts when both are cut (4,692,400 pairs of wires, `programs/one_path.py`). If that held for all such networks, the open question would be answered; it is only observed.
  *Added later still on 26 December 2026:* it does not hold. With 9 wires there is one network, a bridge whose arms conduct 1/3, 3, 1 and 1, in which the wire across and a wire of the arm that conducts 1/3 cost the same when cut alone and the same when cut
  together with a third wire, while the cut of that third wire reverses the current in the one and not in the other (`programs/every_matching.py`, `programs/cut_by_cut.py`; by hand in [EXCLUSIONS.md](EXCLUSIONS.md)). It is no
  exception to the open question, because the network matched with itself in this way does not agree up to two cuts. A weaker form has no exception up to 10 wires, but that is no new evidence: if the matching also keeps the cost of every cut of two
  wires that contains one of the two wires in question, the two networks treat them alike (`programs/rows_of_costs.py`, `programs/cut_by_cut.py`). Up to 10 wires, where this was counted, it is the open question again and no more: wherever two pairs of wires share all these costs, some matching carries one
  into the other and keeps every cost up to two cuts. *(Added on 27 December 2026: with 11 wires this has since been counted too, with the same result; see "The same tests with 11 wires" at the end of [EXCLUSIONS.md](EXCLUSIONS.md).)* Whether two pairs of wires can share them and still be treated differently is open; if they cannot, the open question is answered with a yes. The small networks give no hint either way.
  *Added after that, on 26 December 2026, by Claude Fable 5.2 (made by Anthropic):* two networks of equal wires, matched one to one, agree after every set of cuts exactly if they have the same ways from terminal to terminal (Statement 6 in [EXCLUSIONS.md](EXCLUSIONS.md)).
  So the open question asks whether, for networks with current in every wire, the conductance and the costs of every one and every two cuts, wire by wire, fix the ways. No exception is known: none has at most 11 equal wires, and none lies in the families of networks with long chains that `programs/chains.py` and `programs/same_ways.py` went through. *(Added on 27 December 2026: for 11 wires this rests, in this repository, on one program, `programs/pairs_by_paths.py`; two referees reported the same from searches of their own, which are not included here.)*

## Corrections

Open an issue. A wrong number, a gap in the lemma or a missed reference is exactly what this repository asks for. Corrections are recorded with a date next to the claim they change;
published text is not rewritten in silence.

## Licence

Text, data and pictures: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Programs: MIT licence. See `LICENSE`.
