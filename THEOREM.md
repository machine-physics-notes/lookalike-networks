# Faults that hide behind faults: the theorem, its proof and the sizes

**AI-generated (models: Claude Opus 5.6, by Anthropic, and for the parts named under [Credit](#credit) GPT-6, by OpenAI) and not peer reviewed.** No person has checked it.
This page belongs to the [README](README.md).

All wires are equal, with resistance 1, and there is at most one wire between any two points. A network is connected and has two different terminals, S and T. *Cutting* a wire takes it out. A path of n wires in a row has resistance n.

## Theorem

For every k ≥ 1 and every whole number N ≥ 2 there are two networks with the same number of points and the same number of wires, and a one-to-one match between their wires, such that

- **(a)** after any k or fewer cuts in the first network and the matching cuts in the second, the two conduct exactly equally well;
- **(b)** some k + 1 cuts leave at most the share 1/N of the conductance of the first network, while any k + 1 cuts leave at least the share 1 − 1/N of that of the second.

| k | wires in each network | left of the first network | example, N = 10 |
|---|---|---|---|
| 1 | 18N + 4, and 12N + 26, which is less from N = 4 on | nothing | 146 wires |
| 2 | 8N³ + 72N² + 96N + 69 | exactly 1/(2N + 1) | 16,229 wires |
| any | fewer than 51 k⁵N⁴ | at most 1/N | k = 3: 26 million wires |

- **(c)** Every such pair, however it is built, has at least (k + 2)² · k/(k + 1) · (N − 2)²/(N − 1) wires in each network.
- **(d)** Suppose the two networks, the match included, are equal outside a part that hangs on the same two points m and n in both and has no terminal inside (S or T may be m or n; we call the common outside the *frame*), and at least one of the k + 1 cuts in (b) lies outside this part. Then each network has more than (N − 1)³ wires.
  If the two parts are again equal outside a smaller part that hangs on the same two points in both and has neither m nor n inside, and at least one of the cuts lies between the two, each network has more than 4(N − 2)⁴ wires.
- **(e)** If the first network still conducts after the k + 1 cuts in (b), it has at least k/(k + 1) · N(N − 2)²/(N − 1) wires, so the number grows at least like N².

So the number of wires has to grow at least in proportion to N. For k = 1 this is the right order: (c) and 12N + 26 differ by a factor of about 2.7 when N is large. A cut in a common *frame* costs more: at least the third power of N, and at least the fourth if there is a frame inside the frame with a cut in each.
The pair for k = 2 and the ladder (k ≥ 2) are built in these two ways and reach these powers, so better gates cannot lower the powers, only the constants. It matters that the part hangs on two points only: the two networks for k = 1 are equal outside two conductors that hang on three points, one of the two cuts lies
outside them, and 18N + 4 wires are enough.

**Open: which power of N is right for k ≥ 2?** It is exactly 1 or at least 2. Suppose there is, for some k, a single pair with (a) such that some k + 1 cuts stop the first network completely and no k + 1 cuts stop the second. Then a long strong line in front of both gives (b) for every N, with a number of
wires in proportion to N. If there is no such pair, (e) applies to all, and at least the order N² is needed. For k = 1 there is one, the two stations below. For k = 2 we know none. *(Added on 27 December 2026: for k = 2 several kinds of pair have since been ruled out by proof, see [EXCLUSIONS.md](EXCLUSIONS.md), and small networks have been searched without finding one, see the [README](README.md) under "Open". Whether such a pair exists is still open.)*

## Three tools

**Taking wires out never raises the conductance, and joining points never lowers it** (Rayleigh). So a network conducts at least as well as any part of it.

**Strong line.** A *unit* is a bundle of k + 2 paths side by side, each of k + 2 wires. It has resistance 1. When j of its paths are cut, with j ≤ k + 1, it has the resistance (k + 2)/(k + 2 − j) ≤ 1 + j. A strong line of length n is n units in a row. Its
resistance is n, and j ≤ k + 1 cuts, wherever they are, add at most j to it.

**Gate.** Two outer points a, b, two inner points m, n, and four arms:

| a to m | b to m | a to n | b to n |
|---|---|---|---|
| resistance P | 1, one single wire (the *fuse*) | P·Q | Q |

On the way from a to b the voltage divides in the proportion P : 1 at m, and P·Q : Q at n, which is the same. So m and n have the same voltage, whatever is joined between them carries no current, and the resistance between a and b does not depend on it.
**An untouched gate hides its inside.** Its resistance is that of P + 1 beside Q(P + 1), which is (P + 1)Q/(Q + 1). For P = Q = L that is L.

## k = 1: two stations

Take four conductors, each of resistance 2. Two are *weak*, a path of two wires. Two are *strong*, three paths of six wires side by side. Put them into two *stations* in a row, two conductors side by side in each station, behind a strong line of
length H = 2N − 4. In the first network the two weak ones share a station. In the second each weak one stands beside a strong one. The match sends weak to weak, strong to strong and front line to front line.

*(a)* One cut changes one conductor, or the front line. In both networks the changed conductor stands beside one of resistance 2, in a row with an untouched station and the front line. So the resistance is the same.

*(b)* Cutting both weak conductors empties a station of the first network, and nothing gets through. In the second network j ≤ 2 cuts add at most j to the resistance of a station: it is 1 at first, 2 without the weak conductor, 3 if a path of the
strong one is missing too, and at most 3/2 if only paths of the strong one are missing. The front line gains at most j as well. So two cuts raise the resistance from H + 2 to at most H + 4, and at least (2N − 2)/2N = 1 − 1/N is left.

Wires: 9 per unit of the front line, 4 in the weak and 36 in the strong conductors, together 18N + 4. ∎

*With fewer wires.* A *bundle* is three paths of two wires side by side, with resistance 2/3. Take 2N − 4 bundles in a row as front line, and conductors of resistance 4/3: a strong one is two bundles in a row, a weak one is a single wire followed by six paths of two wires side by side. (a) holds as before.
The intact resistance is 4(N − 1)/3. Cutting the single wires of both weak conductors stops the first network. In the second no two cuts add more than 4/3: in the front line two cuts in different paths of the same bundle add 4/3, all others less, and a station gains at most 2/3 by one cut and at most 1 by two. So at least
the share 1 − 1/N is left. Wires: 6(2N − 4) in the front line, 26 in the weak and 24 in the strong conductors, together 12N + 26. ∎

## k = 2: the same stations inside one gate

Take a gate with P = 4N² + 4N and Q = 2N, with a = S and b = T. The arms P and Q are strong lines, the arm P·Q is one path of P·Q wires. Between m and n put the two stations, now with four paths of eight wires in each strong conductor (again resistance 2).

*(a)* If the gate is untouched, its inside does not matter, and the rest is the same in both networks. If it is touched, at most one cut is inside the stations. They then have the same resistance in both networks, as for k = 1, and the rest is the same.

*(b)* First network: cut the fuse and both weak conductors. What is left is the long path and the strong line behind it, with resistance P·Q + Q = Q(P + 1), against (P + 1)Q/(Q + 1) before. So exactly 1/(Q + 1) = 1/(2N + 1) is left.

Second network: j ≤ 3 cuts add at most j to the resistance of a station. (It is 1 at first; without the weak conductor and i paths of the strong one it is 8/(4 − i), that is 2, 8/3 and 4 for i = 0, 1, 2; with the weak one at most 8/5.) If the fuse is whole, the way over the line P
and the fuse has at most the resistance P + 1 + 3. If it is cut, two cuts remain, and the way over P, the stations and Q has at most P + 2 + Q + 2. So the resistance is at most P + Q + 4 = 4N² + 6N + 4 in both cases. Before the cuts it was
(P + 1)Q/(Q + 1) = 4N² + 2N, because P + 1 = (2N + 1)². The share lost is at most (4N + 4)/(4N² + 6N + 4) < 1/N.

Wires: 16(P + Q) in the strong lines, P·Q in the long path, 1 for the fuse and 68 in the stations, together 8N³ + 72N² + 96N + 69. ∎ (Other arms save some: P = 393 and Q = 16 are enough for N = 10, with 12,901 wires, by going through all kinds of three cuts; the simple bound above is not sharp enough there.)

## Any k: a ladder of k gates

Two strong rails, joined by weak rungs. Here ==n== is a strong line of length n.

    S ==H== a_k ==L== a_(k−1) ==L== … ==L== a_0
    T   =   b_k ==L== b_(k−1) ==L== … ==L== b_0

Gate i has the outer points a_i, b_i and the inner points a_(i−1), b_(i−1). Its rungs are the fuse from b_i to a_(i−1), one wire, and the long arm from a_i to b_(i−1), one path of L² wires. So P = Q = L. The last rung, from a_0 to b_0, is *fragile* in the first network,
a single wire, and *robust* in the second, a unit. Both have resistance 1. (At b_0 of the first network hangs a bundle of k + 2 paths that leads nowhere, one with k + 1 wires and the others with k + 2. It carries no current and makes the numbers of points and wires equal. We count it as part of the last rung.) Outside the
last rung the two networks are the same, and that is the match. Inside it the wires may be matched in any way.

*(a)* If no wire of the last rung is cut, both networks consist of the same conductors. Otherwise at most k − 1 cuts lie elsewhere, so at least one of the k gates is untouched. Its inside does not matter, and outside it the two networks are the same.

*(b)* The intact resistance is H + L in both networks.

First network: cut the k fuses and the last rung. Then only the k long arms join the rails. Even with perfect rails they conduct at most k/L² together. So at most the share k(H + L)/L² is left.

Second network: go along the upper rail, over the last rung and back along the lower rail. That is a strong line of length H + 2kL + 1, and k + 1 cuts add at most k + 1. So at least the share (H + L)/(H + 2kL + k + 2) is left.

With L = 3k²N² and H = 2kNL the first share is (2kN + 1)/(3kN²) ≤ 1/N. The second is at least 1 − 1/N, because N((2k − 1)L + k + 2) ≤ H + 2kL + k + 2, which follows from N(k + 2) ≤ NL.

Wires: (k + 2)²(H + 2kL + 1) + k(L² + 1). Divided by k⁵N⁴ this falls when k or N grows, and at k = 1, N = 2 it is 50.1. ∎

Both ladders still conduct after any k + 1 cuts. A rail breaks only if all k + 2 paths of one unit are cut, and if both rails are whole, all rungs would have to go, at least 2k + 1 ≥ k + 2 wires.

## At least so many wires

*Proof of (c).* Let R be the intact resistance, the same for both networks by (a) without cuts, and F a set of k + 1 wires of the first network whose loss leaves at most the share 1/N. Take one wire e of F.

1. Put e back and leave the other k wires of F out. By (a) this network conducts like the second one after the matching k cuts, so by (b) its resistance is at most RN/(N − 1). (One more cut would not raise the conductance.)
2. Let j be the current in it when 1 unit flows from S to T, and θ the part that goes through e. The other part, 1 − θ, goes along paths that avoid all of F. Along every path the voltage falls by at most RN/(N − 1), and in no wire is this part larger than j,
   so it dissipates at most (1 − θ)RN/(N − 1). But what is left without F has at least the resistance NR, so the same part dissipates at least (1 − θ)²NR. Hence 1 − θ ≤ 1/(N − 1), that is θ ≥ (N − 2)/(N − 1).
3. Let i be the current in the intact network. It has the least dissipation among all unit currents, and the dissipation of j exceeds it by exactly the sum of the squares of j − i (Thomson). By step 1 that is at most R/(N − 1).
4. Do this for every wire e of F and keep the one through which i is smallest; call this value μ (counted in the direction of j, so it may be negative). On e the currents j and i differ by at least θ − μ. On the other k wires of F the current j is 0, and if μ > 0 the
   current i is at least μ there. So R/(N − 1) ≥ (θ − μ)² + kμ² ≥ θ² · k/(k + 1); if μ ≤ 0 it is even at least θ². Hence R ≥ k/(k + 1) · (N − 2)²/(N − 1).
5. The second network still conducts after any k + 1 cuts. So it has k + 2 paths from S to T without a common wire (Menger). If they have n₁, n₂, … wires, their conductances add up to 1/n₁ + 1/n₂ + … ≤ 1/R. By the Cauchy–Schwarz inequality the number of wires is at least
   n₁ + n₂ + … ≥ (k + 2)²R. ∎

(Step 2 uses that a current without loops splits into paths from S to T, all in the direction of the current. The paths of step 5 may share points; pulling such points apart does not raise the conductance. For N = 2 the statement is empty.)

*Two facts about one resistor.* In a network of resistance R a resistor r carries the share θ < 1 of the current from S to T. Let L be the resistance of the network without it. Then

    (1)  L ≤ R/(1 − θ)          (2)  L ≥ R + θ²r/(1 − θ).

(1) is step 2 once more: the part of the current that avoids the resistor dissipates at most (1 − θ)R and at least (1 − θ)²L. For (2) look at the network without the resistor. Let w be the resistance between the two points where it was, and c the voltage between them when
1 unit flows from S to T. Then θ = c/(r + w) and L = R + c²/(r + w) = R + θ²(r + w). By reciprocity c is also the voltage between S and T when 1 unit flows from one of the two points to the other, so it is not larger than the voltage w between these points themselves.
Hence θ ≤ w/(r + w), that is r + w ≥ r/(1 − θ).

*Proof of (d), one frame.* For N = 2 the statement is trivial, so let N ≥ 3. After all k + 1 cuts the parts have the resistances t₁ (first network) and t₂ (second) between m and n. These differ (t₁ may be infinite), because otherwise the two networks would conduct equally well, against (b) for N ≥ 3. Let z be one of the cuts in the frame and
E the frame after its other cuts, without the part.

- After all cuts but z the two networks are E with t₁ and E with t₂ between m and n. By (a) they have the same resistance R′. A resistor t between m and n gives the resistance a − c²/(t + w), where a is the resistance of E, and c and w are as in the proof of (2). This rises strictly with t unless c = 0. (If S and T were not connected in E, all current would go through the part, and the resistance would also rise strictly with t; so they are connected.) So there is no
  voltage between m and n, E alone has the resistance R′ as well, and nothing changes if m and n are joined into one point. Taking wires out does not lower the resistance, so R ≤ R′, and by (b) R′ ≤ RN/(N − 1).
- Let θ be the share of the current of E that goes through z, and L the resistance of E without z. It is at least that of the first network after all cuts, so L ≥ NR. (If S and T were not connected in E without z, all current would go through z. This would stay so with m and n joined, and the second network would
  break.) Put q = L/R′. Then q ≥ N − 1, and by (1) 1 − θ ≤ 1/q.
- Join m and n. By (2), E without z now has at least the resistance R′ + θ²/(1 − θ) ≥ R′ + (q − 1)²/q. The second network after all cuts has at least this resistance, and by (b) at most RN/(N − 1). So

      (3)  (q − 1)²/q ≤ RN/(N − 1) − R′.

- If q ≥ N, use R ≤ R′: (3) gives R′ ≥ (N − 1)(q − 1)²/q, so L = qR′ ≥ (N − 1)(q − 1)² ≥ (N − 1)³. If q < N, use R ≤ L/N = qR′/N: (3) gives q > N − 1 and L ≥ (N − 1)(q − 1)²/(q − N + 1). This falls as q rises to N, and there it is (N − 1)³.
- A path from S to T in E without z has at least L wires, and z is one more. ∎

(For the frame alone this is sharp: the gate with P = N(N − 2) and Q = N − 1 has L = (N − 1)³.)

*Two frames.* Again let N ≥ 3. With a resistor t between m and n, E without z has the resistance f(t) = L − c²/(t + w), where c and w now belong to E without z, and c ≤ w. We know f(t₁) ≥ NR, f(t₂) ≤ RN/(N − 1) and f(0) > R. From (3) with R ≤ R′ and q ≥ N − 1 we get R ≥ (N − 2)².

- f(t₁) − f(t₂) = c²(t₁ − t₂)/((t₁ + w)(t₂ + w)) ≤ t₁ − t₂, so t₁ ≥ NR − RN/(N − 1) = NR(N − 2)/(N − 1).
- The share of t₂ is φ = c/(t₂ + w), and by (1) 1 − φ ≤ f(t₂)/L ≤ 1/(N − 1). Since f(t₂) − f(0) = c²t₂/(w(t₂ + w)) ≥ φ²t₂, we get t₂ < R/(N − 1)/φ² ≤ ρ with ρ = R(N − 1)/(N − 2)². By the bound for R, ρ ≥ N − 1.
- Now look at the two parts themselves, as networks between m and n. Let z₂ be a cut in the inner frame and E₂ the inner frame after its other cuts. After all cuts but z₂ the two networks are equal by (a), and f is strictly increasing, so the two parts have the same resistance s. As before (also for E₂ between m and n, which must therefore connect them), the points on
  which the innermost parts hang have the same voltage, and E₂ alone has the resistance s. Let θ₂ be the share of z₂ in E₂ (less than 1, because otherwise t₂ would be infinite) and L₂ the resistance of E₂ without z₂; it is at least t₁. As in the step before (3), with q₂ = L₂/s,
  t₂ ≥ s + (q₂ − 1)²/q₂ > s + L₂/s − 2 ≥ 2√L₂ − 2. So t₁ ≤ L₂ < (1 + t₂/2)² ≤ (1 + ρ/2)².
- The lower bound for t₁ is ρN(N − 2)³/(N − 1)². With the upper one, N(N − 2)³/(N − 1)² < 1 + 1/ρ + ρ/4. For N ≥ 4 we have N(N − 2)/(N − 1)² ≥ 8/9 and ρ ≥ 3, so ρ > 32(N − 2)²/9 − 16/3 ≥ 2(N − 2)². For N = 3 we know ρ ≥ 2, which is 2(N − 2)² as well.
- The outer frame has at least L ≥ NR wires, the inner one at least L₂ ≥ t₁. Together that is at least NR(2N − 3)/(N − 1) = ρ(N − 2)² · N(2N − 3)/(N − 1)² ≥ 2ρ(N − 2)² ≥ 4(N − 2)⁴, and z is one more. ∎

*Proof of (e).* What is left of the first network has at least the resistance NR. So it contains a path from S to T of at least NR wires, and step 4 bounds R from below. ∎

*A single pair is enough.* Let the two networks have the resistances r before the cuts, and let r′ be the largest resistance of the second after k + 1 cuts. Put a strong line of length H in front of both. (a) stays true, because cuts in the front line do the same to both. The first network is still stopped. The second keeps at
least the share (H + r)/(H + r′ + k + 1), which is at least 1 − 1/N if H is at least N(r′ + k + 1). That takes (k + 2)²H wires and those of the pair. ∎

## Checked by a program

`programs/nested_bridges.py` takes about half a minute and works with fractions. The small networks it takes literally: it makes every set of up to k + 1 cuts, for the ladder with k = 2 (100 wires) every set of up to two. For the large ones it goes through every *kind* of set of cuts, that is, how many are in which strong line and how they are
spread over its units, and which weak parts are cut.

| | wires | worst k + 1 cuts leave of the first | of the second |
|---|---|---|---|
| k = 1, stations, N = 3 | 58 | 0 | 2/3 |
| k = 1, stations with bundles, N = 4 | 74 | 0 | 3/4 |
| k = 2, one gate, N = 10 | 16,229 | 4.8% | 90.7% |
| k = 1, ladder, N = 10 | 149,410 | 6.5% | 95.4% |
| k = 2, ladder, N = 10 | 3,724,818 | 6.4% | 93.2% |
| k = 3, ladder, N = 10 | 26,325,028 | 6.3% | 92.4% |
| k = 2, shorter ladder with L = 487, H = 12,698 | 708,692 | 10.0% | 90.0% |

An unbalanced gate, as a control, gives different readings after two cuts already.

`programs/lower_bounds.py` tries the steps behind (c) and (d) on random networks, also in fractions: facts (1) and (2) on 1,500 networks, the inequality of steps 2 to 4 on 3,001 sets of two to four wires, the steps of (d) on 1,200 frames in which two points have the same voltage. None is violated. The bound (N − 1)³ was tried
on the frames that can hide a factor of 2 or more, 66 choices of the cut wire, and is met exactly by the gates named above.

## Credit

- GPT-6 (OpenAI Codex) was given the bare question, without this page. It found nested balanced bridges with a long front line H, which makes the number of wires a power of k and N, and, for (c), the idea to compare currents that can use only one of the k + 1 wires with the intact current, for the case in which the first network breaks completely.
- Claude Opus 5.6 (Anthropic) had found nested balanced bridges before, in a far larger version. From it are strong lines that are protected unit by unit, the unprotected long arms, the counts, steps 2, 4 and 5 of (c), part (d), the two pairs of stations and the programs.
- Two other sessions of the same model, which only got the text to attack it, added: the first the pair with 12N + 26 wires, part (e) and the remark that a single pair is enough; the second the bound (N − 1)³ (the draft had N(N − 2)²), the smaller arms for k = 2, and the condition in (d) that a cut lies in the frame,
  which the draft had dropped in its summary. A third session read only the passages that had changed after these two readings: it asked for the conditions that the summary on the main page had dropped again, and for the case in the proof of (d) in which S and T are not
  connected in the frame.
- A gate is a small *network isolator*: Kaiser, Latora and Witthaut, *Network isolators inhibit failure spreading in complex networks*, [Nature Communications 12, 3143 (2021)](https://doi.org/10.1038/s41467-021-23292-9), and Kaiser and Witthaut, *Topological theory of
  resilience and failure spreading in flow networks*, [Phys. Rev. Research 3, 023161 (2021)](https://doi.org/10.1103/PhysRevResearch.3.023161). They show that a failure on one side of such a connection does not change the flows on the other side.
  (Abstracts and parts of the text read.) Here a wire of the isolator itself can fail, and isolators inside each other hide the weak spot.
- The balanced bridge is Christie's (1833) and Wheatstone's (1843).
