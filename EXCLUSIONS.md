# Stopping pairs for two failures: two kinds of pair that cannot occur

**AI-generated (models: GPT-6, by OpenAI, working in Codex, for the proofs; Claude Fable 5.2, by Anthropic, for this write-up and the test programs; Claude Opus 5.6, by Anthropic, as referee; Claude Sonnet 5.6, by Anthropic, for a literature search) and not peer reviewed.**
Added on 25 December 2026. The proofs are GPT-6's; they were worked through again by hand and are written here in other words, so mistakes in the wording are Claude Fable 5.2's.
No person has checked them. Please report mistakes in the issue tracker of this repository.
*Added later on 25 December 2026:* a third statement with a third proof by GPT-6, Statement 3 below. It rules out a kind of pair that contains the first two, so the title now
says less than the file does; it is left as it was. Since then the line above names one more model and says "the proofs" where it said "both proofs".

## What is asked

Networks of equal wires (conductance 1 each) with two terminals; a wire joins two different points. In a pair of networks the wires are matched one to one. Write C for the
conductance between the terminals, C_i for the conductance after wire i is cut and C_ij after wires i and j are cut. Two networks *agree up to two cuts* if C, every C_i and every
C_ij are the same in both, for matched wires. A *stopping pair for two failures* is a pair that agrees up to two cuts although some three cuts stop the first network completely and
no three cuts stop the second. In general, a stopping pair for k failures agrees after every set of at most k matched cuts, while some k + 1 cuts stop the first network and no
k + 1 cuts stop the second. The README, under "Open", says why such a pair would matter. For one failure such pairs exist; for two, none is known.

Here two kinds of pair are ruled out: two series-parallel networks, and a bundle of paths with any partner. Since a pair that agrees after every set of at most k cuts, with k
at least 2, agrees up to two cuts, both statements also rule out these pairs for more than two failures.
*Added later on 25 December 2026:* Statement 3 rules out a third kind: a network in which every wire carries current and no single cut reverses a current, with any partner.
Every series-parallel network is such a network.

## Statement 1: two series-parallel networks

A *series-parallel network* is a single wire, or several series-parallel networks in a row (in series), or several of them side by side between the same two points (in parallel).

**Statement 1.** If two series-parallel networks of equal wires agree up to two cuts, they have the same conductance after every set of matched cuts. So the same sets of cuts
stop them, and they are not a stopping pair for two failures or for more.

Two cuts are needed: the stopping pair for one failure with ten wires in the README consists of two series-parallel networks. They agree after every single cut, and under no
matching of the wires do they agree after every pair of cuts (second line of [bundle_partner.txt](bundle_partner.txt)).

The proof goes through a rule that holds for any positive conductances of the wires, equal or not.

**The tree.** Write down how the network was put together: a tree whose leaves are the wires and whose inner nodes are marked "series" or "parallel". Merge every node with a child
of the same kind. Then the kinds alternate along every branch and every inner node has at least two children. For two wires i and j let N(i, j) be the lowest node that has both below
it; the two wires lie below two different children of it.

**Sign rule.** Put D_ij = C - C_i - C_j + C_ij. If N(i, j) is a series node, D_ij > 0. If it is a parallel node, D_ij <= 0 (zero can occur: for two wires side by side D_ij = 0).

*Proof.* (a) Let N be a node and z the conductance of the part of the network below it, between its own two end points. As long as nothing outside N is touched, the conductance of
the whole network is E(z) = (a z + b)/(c z + d) with a, d > 0, b, c >= 0 and a d - b c > 0. Indeed, going up from N to the root, a parallel node adds the conductance y > 0 of the
other children (z becomes z + y), and a series node puts their resistance r > 0 in a row with it (z becomes z/(1 + r z)); both maps have this form, with matrices (1, y; 0, 1) and
(1, 0; r, 1), and so has every product of them (entries not negative, determinant 1, diagonal entries at least 1). If N is the root itself, E(z) = z. Hence, for z >= 0,

    E'(z) = (a d - b c)/(c z + d)^2 > 0,        E''(z) = -2 c (a d - b c)/(c z + d)^3 <= 0:

E rises strictly and is concave. In terms of the resistance R = 1/z of the part, G(R) = E(1/R) = (a + b R)/(c + d R), and for R > 0

    G'(R) = -(a d - b c)/(c + d R)^2 < 0,       G''(R) = 2 d (a d - b c)/(c + d R)^3 > 0:

G falls strictly and is strictly convex; as R grows without bound it tends to b/d = E(0), written G(infinity).

(b) Cutting a wire strictly lowers the conductance of every part that contains it. (Apply (a) inside that part, with the wire in the place of N: the conductance of the part rises
strictly with the conductance of the wire, and the cut sets that to 0.)

(c) Now let N = N(i, j), and let X and Y be the children of N that contain i and j. Cutting i changes X and nothing else below or outside N; cutting j changes only Y. Let x and y be
the conductances of X and Y, and x' < x and y' < y the ones after the cut inside (x' or y' may be 0).

If N is a parallel node, its conductance is x + y plus that of its other children. The cuts lower it by alpha = x - x' > 0, by beta = y - y' > 0, and both together by alpha + beta. So

    D_ij = [E(z) - E(z - alpha)] - [E(z - beta) - E(z - beta - alpha)] <= 0,

because the rise of a concave function over an interval of length alpha does not grow when the interval is moved to the right.

If N is a series node, its resistance is 1/x + 1/y plus that of its other children. The cuts raise it by alpha = 1/x' - 1/x and by beta = 1/y' - 1/y, which are positive and may be
infinite (when the cut opens X or Y), and both together by alpha + beta. So

    D_ij = [G(R) - G(R + alpha)] - [G(R + beta) - G(R + beta + alpha)].

If alpha and beta are finite this is positive, because the fall of a strictly convex function over an interval of length alpha gets strictly smaller when the interval is moved to
the right. If alpha is infinite, the two terms with alpha are both G(infinity) and cancel, so D_ij = G(R) - G(R + beta), which is positive because G falls strictly (it is
G(R) - G(infinity) if beta is infinite as well). If only beta is infinite, in the same way D_ij = G(R) - G(R + alpha) > 0.
This proves the rule.

**From the signs to the tree.** Join two wires by a line when D_ij > 0. If the root is a parallel node, no line runs between wires below different children, and the wires below
one child hang together: the child is a single wire, or a series node, and below a series node every wire is joined to every wire below another child. So the pieces of this
drawing are exactly the children of the root. If the root is a series node, the same holds for the opposite drawing (a line when D_ij <= 0). A drawing on two or more points
and its opposite cannot both fall into several pieces: if the drawing does, two points of different pieces are joined in the opposite, and two points of one piece are both joined
there to any point of another piece. So the signs tell which kind the root is and which wires lie below each child, and the same step is repeated inside each child (for two wires
below one child, N(i, j) lies below that child too, so the same numbers D_ij serve).
The numbers C, C_i and C_ij therefore fix the tree, with the name of a wire at every leaf.

**End of the proof of Statement 1.** For equal wires the tree gives the conductance after every set of cuts: a leaf counts 1, or 0 if cut; a parallel node adds the conductances of
its children; a series node adds their resistances and conducts nothing if a child conducts nothing. The order of the children does not enter. Two series-parallel networks that
agree up to two cuts have the same signs, hence the same tree with matched wires at the leaves, hence the same conductance after every set of matched cuts.

The proof needs both networks to be series-parallel. For the bridge of five equal wires the signs happen to fit a series-parallel tree, but that tree belongs to another network:
it gives the wrong conductance for 22 of the 32 sets of cuts, and 2 instead of 1 with no cut at all (`sp_sign_rule.py` prints the signs, the tree and this count). So nothing is said
here about a series-parallel network whose partner is not series-parallel, except for bundles (Statement 2).

## Statement 2: a bundle of paths, with any partner

A *bundle* is a number of paths side by side between the terminals that share nothing but the terminals; path g has L_g wires. It is a series-parallel network of a simple kind.

**Statement 2.** Let A be a bundle and B any network with two terminals and the same number of equal wires; B need not be series-parallel, and several wires may join two points.
If A and B agree up to two cuts, then in B the wires matched with each path of A form a path between the terminals, and these paths share nothing but the terminals: B is the same
bundle. So A and B have the same conductance after every set of cuts and the same sets of cuts stop them. A bundle is therefore in no stopping pair for two failures or for more,
neither as the first network nor as the second.

*What A looks like.* C = sum of 1/L_g. Cutting one wire of path g, or two wires of path g, removes that path: C - C_i = C - C_ij = 1/L_g for i, j in path g. Only these numbers
are used below: C, the single cuts, and the pairs of cuts inside one path.

*Proof.* Give every wire of B a direction. A list of numbers, one for each wire, is a *drop list* if it comes from some choice of potentials at the points: the number of a wire is
the potential at its tail minus the potential at its head. Let W be the drop lists that come from potentials equal to 0 at both terminals. The drop lists with potential 1 at the
first terminal and 0 at the second are one of them plus any member of W. Among these, the true one, v, has the smallest sum of squares (for equal wires the true potentials make
the heat as small as it can be), that sum is the conductance, C = |v|^2, and v is perpendicular to W. The entries of v are also the currents in the wires.

Let e_i be the list with 1 at wire i and 0 elsewhere, and p_i its perpendicular projection onto the lists perpendicular to W. For any list u perpendicular to W, the entry of u at
wire i is <u, e_i> = <u, p_i>.

*Step 1: what a cut costs.* Without wire i the conductance is the smallest sum of squares over all wires but i, that is, the squared distance from v to the space spanned by W and
e_i. This space is spanned by W and p_i, which are perpendicular, and v is perpendicular to W. In the same way W, e_i and e_j span the same space as W, p_i and p_j. So

    C - C_i = squared length of the projection of v onto the line through p_i (zero if p_i is zero),
    C - C_ij = squared length of the projection of v onto the space spanned by p_i and p_j.

*Step 2: inside a path the lists p are parallel.* Let i and j be two wires of B matched with the same path g of A. Then C - C_i = C - C_j = C - C_ij = 1/L_g > 0. Let q be the
projection of v onto the span of p_i and p_j. The projection of v onto the line through p_i is the projection of q onto that line, and it is as long as q; so q lies on that line.
In the same way q lies on the line through p_j, and q is not zero. So p_j = t p_i with a number t that is not zero.

*Step 3: every route uses whole paths.* Let a route be a way through B from the first terminal to the second that passes no point twice, and let s be its list: 1 or -1 at its
wires, according to their directions, 0 elsewhere. For a member of W the sum of its numbers along the route is the potential at the start minus the potential at the end, which is
0. So s is perpendicular to W, and its entries at i and j satisfy s_j = <s, p_j> = t <s, p_i> = t s_i. Hence a route uses wire j exactly when it uses wire i; and if some route
uses them, t is 1 or -1.

*Step 4: one falling route through each path.* Let i be any wire of B, matched with a wire of path g. Since C - C_i > 0, step 1 says that v is not perpendicular to p_i, so the
current v_i = <v, p_i> is not zero. Wire i therefore lies in the piece of B that holds both terminals (in any other piece all drops are zero). There, at every point other than the
terminals, as much current flows in as out, and the potential is the mean of the potentials at the other ends of its wires, so it lies between 0 and 1. Now follow the current
forward from wire i: at a point other than a terminal where current arrives, current leaves through some wire, to a point of strictly lower potential. The potential falls at every
step, so no point comes twice, the walk ends, and it can only end at a terminal; this is the second one, because the potential of the first is the highest and cannot be reached by
going down. Backward, with strictly rising potential, the walk ends at the first terminal. Together: a route through wire i along which the potential falls all the way.
By step 3 it contains every wire j of the same path g, and t is 1 or -1, so that the current v_j = <v, p_j> = t v_i has the same size as v_i. Call this size u_g. On the route the
potential falls from 1 to 0, and the L_g wires of g take u_g each. So L_g u_g <= 1, with equality only if the route has no other wire.

*Step 5: counting.* Every wire of B is matched with a wire of some path g and carries a current of size u_g. So

    C = |v|^2 = sum of L_g u_g^2 <= sum of L_g (1/L_g)^2 = sum of 1/L_g = C.

Equality must hold everywhere: L_g u_g = 1 for every g, and the falling route through path g consists of the wires of g and no others.

*Step 6: the end.* In B the wires of each path g thus form a route by themselves. Two of these routes, for paths g and h, share no point other than the terminals: at a shared point
one could change from the route of g to the route of h and get a route (the potential keeps falling, so no point comes twice) that has the wires of g before the shared point and
lacks those after it, at least one each, against step 3. All wires of B are matched, so there are no others. So B consists of the same paths as A, with matched wires in matched
paths, and everything that can be said about cuts is the same for both.

## Statement 3: a network in which no single cut reverses a current, with any partner

*Added later on 25 December 2026.* The proof is GPT-6's. It was worked through again by hand and is written here in other words by Claude Fable 5.2; the tests are described
under "What the programs check".

Hold the terminals at potentials 1 and 0. A wire *carries current* if the potentials at its two ends differ; otherwise it is *idle*. Cutting a wire *reverses* the current in
another wire if that wire carries current before the cut and after it, in opposite directions. A current that the cut stops is not reversed.

**Statement 3.** Let A and B be networks of equal wires with two terminals and matched wires that agree up to two cuts. Suppose that every wire of A carries current and that
cutting a single wire of A never reverses the current in another wire of A. Then A and B have the same conductance after every set of matched cuts. So the same sets of cuts
stop them, and they are not a stopping pair for two failures or for more, whichever of them is taken as the first. Nothing is asked of B: it may have another number of points
and its currents may reverse; in both networks several wires may join two points.

**Every series-parallel network is such an A**; this is shown after the proof. So a series-parallel network is in no stopping pair for two failures or for more, with any
partner, neither as the first network nor as the second. That settles the question with which this file ended. As far as conductances after cuts go, Statement 3 contains
Statements 1 and 2. Their proofs give more: the tree of the network from the signs, and that the partner of a bundle is the same bundle.

The two conditions on A hold for more networks than the series-parallel ones. The smallest other example has seven wires: terminals 0 and 1 and the wires 02, 02, 03, 12, 13, 13
and 23, a bridge with two doubled arms. It conducts 7/5, its middle wire 23 carries 1/5, and no single cut reverses a current. Two cuts can: without both wires 02 the
middle wire carries 1/7 the other way. Statement 3 asks about single cuts only, and the series-parallel networks, in which no number of cuts reverses a current, are a
smaller class than the networks it covers.

What cannot be left out, and what is not known:

- *Two cuts.* The pair with ten wires for one failure (README) consists of two series-parallel networks, and they agree after every single cut. Four wires are enough to
  see it: take two paths of two wires side by side between the terminals, the wires 02, 21 and 03, 31, and match this network with itself so that 21 and 31 change places.
  Every single cut leaves 1/2 on both sides; the cuts of 02 and 21 leave 1/2, the matched cuts of 02 and 31 leave nothing. With fewer than four wires no two networks agree
  after every single cut and differ later: `programs/small_pairs.py` goes through every network with one to four wires, idle wires and loose pieces included. With four
  wires it finds this network and one more, two wires side by side followed by two more side by side (02, 02, 12, 12), each against itself. Both are series-parallel, so
  one cut is not enough even then.
- *Current in every wire of A.* Take terminals 0 and 1, a square of the wires 02, 03, 12 and 13, and across it, from point 2 to point 3, two wires side by side to a point 4
  and two more side by side from there: 24, 24, 43, 43. Points 2 and 3 are at the same potential, so the four wires across are idle, and no single cut reverses a current.
  Match this network with itself so that one wire 24 and one wire 43 change places. The two sides agree up to two cuts and differ after 16 of the 56 sets of three cuts:
  without 02 and both wires 24 the network conducts 1/2, without 02, one wire 24 and one wire 43 it conducts 4/7. This pair with 8 wires was found by one of the referees.
  Another found the same with two paths of two wires, 2-4-3 and 2-5-3, across the square, and reports that a complete search found no pair of this kind with fewer than 8
  wires. A referee of the second round, with a complete search of its own through all networks with up to 8 wires, idle wires and loose pieces included, reports the same,
  and that with 8 wires these two networks, each against itself, are the only ones. Neither search was repeated here. The pair with 14 wires in the README (a bridge inside a bridge, under "More failures at a time") is of the same kind: ten idle
  wires in each network, no reversal, and different after 80 of the 364 sets of three cuts (`programs/known_pair.py` for both pairs).
- Whether the condition on reversals can be left out when every wire carries current is not known. Leaving it out would say: two networks without idle wires that agree up to
  two cuts agree after every set of cuts. Among the networks with at most 8 wires there is no exception (`programs/partner_search.py`), and two of the referees, each with a
  program of its own, report none with at most 11 wires; those two searches were not repeated here.

**Proof.** The notation is that of the proof of Statement 2, used for A and for B separately. Give every wire a direction. A list of numbers, one for each wire, is a drop
list if it comes from potentials at the points; W is the set of drop lists of potentials that are 0 at both terminals; v is the true drop list for potentials 1 and 0 at the
terminals. It is perpendicular to W, its entries are the currents, and C = |v|^2. e_i is the list with 1 at wire i and 0 elsewhere, and p_i is its perpendicular projection
onto the lists perpendicular to W. For a list u perpendicular to W the entry at wire i is u_i = <u, e_i> = <u, p_i>. In particular v_i = <v, p_i>, and the entry of p_i at
wire j is <p_i, p_j>.

*Step 1: what a set of cuts costs.* For a set S of wires write K_S = C - C_S, and K_i and K_ij for one and two wires. (The D_ij of Statement 1 is K_i + K_j - K_ij.) Then

    K_S = squared length of the projection of v onto the space spanned by the lists p_i with i in S.                    (1)

This is step 1 of the proof of Statement 2, for any number of cuts. The network without the wires of S has the same points, so the same potentials may be chosen for it
(the true potentials may change), and its conductance is the smallest sum of squares over the wires that are left, taken over all drop lists with potentials 1 and 0 at the
terminals. That is true also when the cuts have set a piece
of the network loose or have parted the terminals (then the smallest sum is 0). The drop lists in question are v plus the members of W, and the sum of the squares at the
wires outside S is the squared distance to the span of the e_i with i in S. So C_S is the squared distance from v to the space spanned by W and these e_i, which is also spanned
by W and the p_i with i in S. Since v and the p_i are perpendicular to W, that squared distance is |v|^2 minus the squared length in (1).

*Step 2: the currents after one cut.* Let i be a wire with p_i not zero, and let v' = v - t p_i be the part of v perpendicular to p_i, so t = <v, p_i>/|p_i|^2. Then v' is
the true drop list of the network without wire i, with 0 standing at wire i. Indeed v' is perpendicular to W, so its entry at wire i is <v', p_i> = 0. Next, v' + t e_i =
v + t (e_i - p_i) is v plus a member of W: at the wires other than i, v' has the drops of potentials that are 1 and 0 at the terminals. And that v' is perpendicular to W,
with 0 at wire i, says that in the network without i as much current flows into every point other than a terminal as out of it. Only the true drops have these two properties:
the difference of two lists that have them is, at the wires that are left, the drop list of potentials that are 0 at both terminals, and it is perpendicular to every such
list, so to itself, and is zero. (Drops are compared here, not potentials, so this holds also when the cut has set a piece loose or parted the terminals.)
So after the cut of wire i the current in another wire j is

    v'_j = <v', p_j> = <v, p_j> - <v, p_i> <p_i, p_j> / |p_i|^2.                                                       (2)

*Step 3: one cut.* A wire that carries no current can be cut at no cost, because the potentials stay as they are. For a wire with current, v_i = <v, p_i> is not zero, so
p_i is not zero and by (1) K_i = <v, p_i>^2/|p_i|^2 > 0. So a wire carries current exactly when K_i > 0. In A every wire does; the K_i of B are the same numbers; so every wire
of B carries current as well. Now direct every wire along its current, in A by the currents of A and in B by those of B. (Turning a wire round changes the sign of its entry
in every drop list and changes no conductance, with or without cuts. So the numbers K, which are all that A and B are known to share, do not depend on the directions.) Then
v_i > 0 for all i. Put

    n_i = p_i/|p_i|   (a list of length 1),          y_i = <v, n_i> = v_i/|p_i| > 0.

By (1), K_i = y_i^2. So y_i is the square root of K_i: the same number in A and in B.

*Step 4: two cuts.* For two wires i and j put r_ij = <n_i, n_j>. It lies between -1 and 1, and it belongs to the network: r^A_ij in A, r^B_ij in B. By (2), after the cut
of i the current in j is

    |p_j| (y_j - r_ij y_i).                                                                                             (3)

If n_j is neither n_i nor -n_i, the span of p_i and p_j is spanned by n_i and n_j - r n_i (r for r_ij), which are perpendicular, the second of squared length 1 - r^2 > 0. By (1)

    K_ij = y_i^2 + (y_j - r y_i)^2/(1 - r^2),

and sorted by powers of r, with y_i^2 = K_i and y_j^2 = K_j,

    K_ij r^2 - 2 y_i y_j r + K_i + K_j - K_ij = 0.                                                                      (4)

If n_j = n_i, then r = 1, y_j = y_i and K_ij = K_i = K_j, and (4) holds as well; n_j = -n_i cannot be, because y_i and y_j are both positive. So r^A_ij and r^B_ij are roots of
one and the same equation (4), whose coefficients are fixed by the conductances after at most two cuts. Its roots are

    r = ( y_i y_j ± sqrt( (K_ij - K_i)(K_ij - K_j) ) ) / K_ij

(by (1), K_ij is at least K_i and at least K_j, and it is positive).

*Step 5: in A it is the smaller root.* Let the two roots be different; then K_ij > K_i and K_ij > K_j. Name the two wires so that y_i >= y_j.
If y_i > y_j, put r = y_j/y_i into the left side of (4): it becomes (K_i - K_j)(K_i - K_ij)/K_i, which is negative. So y_j/y_i lies strictly between the two roots, and for the
larger root y_j - r y_i < 0: by (3) the cut of i would reverse the current in j. In A that does not happen.
If y_i = y_j, (4) reads (r - 1)(K_ij r + K_ij - 2 K_i) = 0. The root 1 would mean n_i = n_j and then K_ij = K_i, which is not so here; the other root, 2 K_i/K_ij - 1, is the
smaller one.
So every r^A_ij is the smaller root of (4), and r^B_ij is one of the roots of the same equation. If the two roots are equal, r^A_ij and r^B_ij are both that root; and for
i = j both are 1. Hence

    r^B_ij >= r^A_ij   for all i and j.                                                                                 (5)

(One of the referees found a shorter way to say this. By (3) and (4), the product of the two currents after a cut, the one in j after the cut of i and the one in i after the
cut of j, is |p_i| |p_j| (1 - r^2)(y_i y_j - K_ij r). When the two roots are different, r is neither 1 nor -1 (step 4: r = 1 goes with K_ij = K_i = K_j, a double root, and
r = -1 cannot be), so 1 - r^2 > 0; and y_i y_j/K_ij is the mean of the two roots. So the product is negative for the larger root and positive for the smaller. The two
currents are never both reversed: with y_i >= y_j the current in i after the cut of j, |p_i| (y_i - r y_j), is not negative, because r is at most 1. So of two different
roots r is the larger exactly when one of the two cuts reverses the current in the other wire, and the smaller exactly when neither does.) A reversed wire is always one
whose own cut costs less than the cut that reverses it.

*Step 6: a sum that must be zero.* In either network v is the sum of the lists v_i e_i, and since v is perpendicular to W, projecting gives v = sum of v_i p_i = sum of x_i n_i
with x_i = v_i |p_i| > 0. The products of this with n_j and with v are

    y_j = sum over i of x_i r_ij   (with r_ii = 1),              C = |v|^2 = sum over i of x_i y_i.                      (6)

Both lines hold in A, with x^A and r^A, and in B, with x^B and r^B; y and C are the same in both. Therefore

    sum over i and j of x^A_i (r^B_ij - r^A_ij) x^B_j  =  sum over i of x^A_i y_i  -  sum over j of y_j x^B_j  =  C - C  =  0.

(In the part with r^A, sum over i first: by the first line of (6) for A the inner sum is y_j. In the part with r^B, sum over j first: the inner sum is the sum of
r^B_ij x^B_j, which is y_i by the first line of (6) for B because r^B_ij = r^B_ji; both tables are symmetric, since r_ij = <n_i, n_j>. Then use the second line of (6)
twice.) By (5) no term of the double sum is negative, and the numbers x are all positive. So every term is zero: r^B_ij = r^A_ij for all i and j.

*Step 7: every set of cuts.* For a list c in the span of the n_i with i in S, |v - c|^2 = |v|^2 - 2 <v, c> + |c|^2, and this is smallest when c is the projection of v onto
that span. So the squared length in (1) is the largest value of 2 <v, c> - |c|^2 over these c; with c = sum of b_i n_i it is the largest value of

    2 sum of b_i y_i  -  sum over i and j of b_i b_j r_ij          (i and j in S, the b_i any numbers).

Only y and r enter, and they are the same in A and in B. So K_S is the same in both, and with it C_S = C - K_S, for every set S. This ends the proof.

**Series-parallel networks.** *In a series-parallel network every wire carries current, and cuts, however many, never reverse a current.* Give every wire the direction from
the first end of the network to the second: a single wire runs from the first end to the second; parts in a row keep the direction of the row; parts side by side all run like
the whole. Hold the first end at a potential that is higher than that of the second by V >= 0. Claim: after any set of cuts no wire that is left has a negative drop along its
direction; and without cuts and with V > 0 every drop is positive.

The claim is true for a single wire, whose drop is V. Let it be true for some networks, for every V >= 0. Put them side by side: each is held at the same V between the same
two ends and its other points are its own, so its drops are what they would be if it stood alone, and the claim holds for the whole. Put them in a row, and cut. If every part
still conducts from its first end to its second (without cuts every part does: by the same induction a series-parallel network joins its two ends), the same current I >= 0
passes through all of them, and the voltage across a part is I times its resistance after the cuts:
not negative, and positive if V > 0. The claim for the parts gives the claim for the row. If some part no longer conducts, the two ends of the row are no longer joined
through the row. Then put the potential of the first end of the row on every point of the row that is still joined to it inside the row, the potential of the second end on
every point still joined to that, and any constant on each loose piece. All drops in the row are then 0, so no current enters or leaves any of its points; and since the drops
inside a network are fixed by the potentials of its two ends, these are the true drops: no wire of the row carries current. In both cases no drop is negative.

So with the terminals at 1 and 0 every wire of a series-parallel network carries current, and after any cuts every wire that is left carries current in its old direction or
none at all. Both conditions of Statement 3 hold.

**What the proof gives besides.**

- *The partner has no reversal either.* At the end of step 6 the tables r^A and r^B are equal. By (3) the current in wire j after the cut of wire i is
  |p_j| (y_j - r_ij y_i), in each network with its own |p_j| > 0 and with the same y and r. So a single cut reverses, stops or keeps the current in another wire of B exactly
  where it does in A.
- *A recipe.* For a network in which every wire carries current and no single cut reverses a current, the numbers after at most two cuts give the conductance after every set
  of cuts: take the smaller root of (4) for every pair of wires, then the largest value in step 7. `programs/from_two_cuts.py` does this in exact fractions and compares the
  result with the node equations. If some single cut reverses a current the recipe fails; the reason is with that program below.
- *The signs of Statement 1.* The last term of (4) is the D_ij of Statement 1. The product of the two roots is D_ij/K_ij and their sum is positive. So the smaller root, which
  is the r_ij of a network without reversals, is positive if D_ij > 0, zero if D_ij = 0 and negative if D_ij < 0.
- *Idle wires.* Let A have idle wires. They are the same wires in B, those with K_i = 0, and they drop out of step 6 because their v_i is 0. If no cut of a single wire with
  current reverses the current in another wire with current in A, the proof, read for the wires with current only, gives: A and B have the same conductance after every set of
  cuts that contains no idle wire. A set of cuts that tells A and B apart must then contain an idle wire. It must also contain a wire with current, because cutting idle
  wires alone leaves every potential as it is, in A and in B. In the pair with 14 wires each of the 1,584 sets of cuts after which the two networks differ contains one of the
  ten idle wires and one of the four others, and so does each of the 24 such sets in the pair with 8 wires (`programs/known_pair.py`).
- *Two networks with current in every wire.* Let every wire carry current in A and in B, and let them agree up to two cuts but not after every set of cuts. Then the
  tables r^A and r^B are not equal, or step 7 would give equal conductances. The sum in step 6 is still zero (that part of the step uses neither (5) nor the condition on
  reversals), and its weights x^A_i x^B_j are positive. So some r^B_ij is larger than r^A_ij and some other is smaller. Where r^B_ij is the larger of two different roots,
  B has a reversal (step 5); where r^A_ij is, A has one. So in each of the two networks some single cut reverses a current. A stopping pair for two failures is therefore of one of two kinds: both networks have idle wires, the same ones; or every wire carries current in both
  and each of them has a cut that reverses a current.

## What the programs check

The programs take no number from the proofs: every conductance on which a verdict rests comes from the node equations in exact fractions (`programs/net.py`).

- `programs/sp_sign_rule.py` makes 2,040 random draws of a series-parallel network (2 to 12 equal wires, and 2 to 10 wires with conductances p/q, p and q from 1 to 9; the
  smallest networks come up many times). The sign rule is right for all 47,520 pairs of wires and the opposite rule for none. The tree is rebuilt from the signs alone in every case,
  by the steps of the proof above, and for equal wires the rebuilt tree gives the conductance of the node equations for 408,000 sets of cuts (every set of cuts up to 10 wires, every
  set of at most four cuts for 11 and 12 wires). Output: [sp_sign_rule.txt](sp_sign_rule.txt).
- `programs/bundle_partner.py` takes every bundle of 2 to 7 wires and goes through every network with the same number m of wires on m + 1 numbered points (for 7 wires:
  5,379,616 lists of 7 pairs of points on 8 points). More points are not needed: a network of m wires that uses more either leaves the terminals unjoined or has a loose piece
  whose wires carry no current, and neither can agree with a bundle. To save time the program first drops, in floating point, the networks whose conductance or single-cut
  conductances differ from the bundle's by more than 0.000001; the error of that step is below 0.00000001, so it cannot drop a partner, and everything that survives is computed again
  in fractions. 4,272 of the networks with 7 wires agree with a bundle up to two cuts, under 4,581,600 matchings of the wires; each of them is that bundle drawn with other numbers
  at the points, and under no matching do the sets of cuts that stop the two differ. Both numbers are what a direct count gives if the bundles themselves are the only partners:
  the 15 bundles with 7 wires can be drawn in 4,272 ways on 8 numbered points with the terminals fixed, and 4,581,600 matchings exchange wires inside a path and paths of equal
  length. As a test of the test, the pair with ten wires for one failure is reported as different. Output: [bundle_partner.txt](bundle_partner.txt).

A fresh session of Claude Opus 5.6 judged eight statements about all this before it saw any text, with proofs and exact programs of its own, among them two that were false on
purpose, which it refuted. Its own exhaustive tests covered Statement 1 for all pairs of series-parallel networks with up to 7 wires and Statement 2 for up to 6 wires. It then
read this file line by line and found no wrong step; it found a title that claimed too much (as if no series-parallel network could be in any stopping pair), four sentences
that said more than the programs do, a final line in `bundle_partner.py` that did not depend on one count it prints, and six places where a reason or a case was missing.
All of that is worked in above, and `bundle_partner.py` was run again after its correction. It did not see GPT-6's own text.

*Added later on 25 December 2026, for Statement 3.* Eight more files in `programs/`. Currents and conductances come from the node equations in exact fractions (`exact.py`),
which know nothing of the proof. Two programs use the proof on purpose: `proof_steps.py` builds the lists p_i and tries the formulas one by one, and `from_two_cuts.py` tries
the recipe; what they hold the formulas against comes from the node equations. The other programs use no formula of the proof.

- `partner_search.py 8` goes through every network with m wires on m + 1 numbered points, for m = 2 to 8 (145,008,513 lists of 8 pairs of points for 8 wires). More points are
  not needed for a network in which every wire carries current, and only such networks can be A (that is assumed) or B: the cut of a wire lowers the conductance if the wire
  carries current and leaves it unchanged if not, so the partner of a network without idle wires has none. (The program tries both halves of this in exact fractions: every
  single cut of every shape lowers the conductance, and in the dropped networks that it solves exactly, 141,412 cuts of idle wires change nothing.) It keeps one network
  of each shape; renumbering the points and exchanging the terminals do not change the shape. With 8 wires there are 1,353 shapes; 1,193 are series-parallel and 1,202 have
  no single cut that reverses a current. It then lists every matching of the wires of every ordered pair of shapes, a shape with itself included, under which the
  conductances after at most two cuts agree (for 8 wires: 273,150 matchings in 4,167 pairs), and compares the conductances after all 256 sets of cuts. Where A has no
  reversal (272,028 of these matchings, in 3,926 pairs) no difference turns up. That is what Statement 3 says. Where A has a reversal (1,122 matchings in 241 pairs) no
  difference turns up either. Statement 3 does not say that; the program reports this count on a line of its own.
  *What this search can show.* Under every one of the 273,150 matchings the two networks have the same loops: a set of wires, the source between the terminals counted as
  one more wire, has an even number of wires at every point of A exactly if the matched set has in B. The program compares the loops directly. So every partner that the
  search meets is the same network drawn differently (parts in a row in another order, for instance), also in the 2,724 pairs without reversal in which B is another shape
  as defined above; none is another network in that sense. A referee of the second round pointed this out; it is what classical results on graphs, which were not looked
  up for this text, lead one to expect once all conductances agree, and the count does not depend on them. The search therefore does not try Statement 3 on a partner of
  a really different kind, because up to 8 wires there is none. What it shows is that, for networks with current in every wire and at most 8 wires, agreement up to two cuts
  always forced the same loops. For all networks the statement rests on the proof.
  *The last line of the output* asks for more than Statement 3: also that no partner of a network without reversal has a reversal and that no series-parallel network has
  one (the first follows from step 6 with formula (3), as the first point of "What the proof gives besides" says; the second is the paragraph on series-parallel networks; the statement says neither), that a matching keeps the loops exactly if no set of cuts tells the two networks apart, that up to 8 wires every matching found keeps them (one with other loops in a pair where A has a reversal would not contradict Statement 3, but the last line would then say False), that the numbers of shapes, of series-parallel shapes, of shapes
  without reversal, of groups, of pairs and of matchings for 2 to 8 wires are those of a table in the program, and the checks of the program on itself. The table holds the
  numbers on which this program and a separately written program of that referee agree; without it the last line stayed True when the program lost every network that is not
  series-parallel, or never compared two different shapes, as the referee showed by planting such faults. `partner_search_faults.py` plants thirteen faults in
  copies of the program, one at a time, and every copy now ends with False: six of this kind, and seven that a referee of the third round found to pass unnoticed (below).
  *The first step* is in floating point: a wire counts as carrying current above 0.000001 of the voltage, and a leak of 1e-9 from every point to the second terminal keeps
  the equations solvable. Up to 8 wires this cannot go wrong. With the terminals at 1 and 0 every potential is a whole number divided by the number F of ways to choose
  wires that tie every point to exactly one terminal without closing a loop, and F is at most 70 for 8 wires (all these choices have the same number of wires, and among 8 wires there are at most
  70 sets of one size). So a current that is not zero is at least 1/70 of the voltage. The leak moves a potential by at most 64 times the leak, in units of the voltage (at most
  8 points leak, none at a potential above that of the first terminal, and between two points of a joined network with 8 wires the resistance is at most 8), so a current by
  less than 0.0000003 of the voltage, and rounding by far less. (The smallest current the program meets in a shape with 8 wires
  is 1/40 of the voltage.) Beside this argument the program solves about 20,000 of the networks it dropped, for each m, in fractions (all of them up to 5 wires): every
  one has an idle wire or unjoined terminals. The last line also asks that every list of m pairs was gone through (their number is known beforehand), that as many dropped networks were solved as planned, and that an idle wire was cut in each of them with joined terminals. That sample alone could not show that nothing is lost, as the referee remarked: for 8 wires it is one dropped network in
  6,600. Everything after the first step is exact.
  *The list of shapes.* Up to 7 wires the list is made once more without the cheap renumbering that thins out the networks first, and comes out the same; that tries the
  thinning and is not a second way of listing. (For 8 wires this repeat runs only with the word `both` after the 8 and takes more than an hour. It was run once, on 25 December 2026, with the program as it was before the second round; the functions that make the list have not changed since, which was checked by comparing them. It gave the same 1,353 shapes. That output is [partner_search_both_older_version.txt](partner_search_both_older_version.txt).) Two listings that share nothing with this program are those of referees: the same numbers of shapes for
  2 to 8 wires, from a program of the first round and from one of the second. For every m the series-parallel part of the list is also built once more here from the
  trees, without the search: the same shapes.
  *Tests of the test.* The ten-wire pair for one failure is reported as different, after 484 of the 1,024 sets of cuts; the last line asks for that number, which changes when sets with many cuts are skipped. Two wires in a row and two wires that both hang at the first terminal differ only in a loop through the source, and are reported as having other loops; that tries whether the source is counted as a wire. The network with 8 wires, four of them idle, from
  "What cannot be left out" is held against itself: 96 matchings agree up to two cuts, 64 of them are reported as differing later, at up to 24 sets of cuts, and exactly
  the other 32 keep the loops; these numbers can be found by hand (4 ways for the square times 24 orders of the four idle wires, of which 8 keep the two pairs of wires
  side by side together). The same network written with two orders of its wires goes through the grouping and the loop over pairs as if it were two shapes: 4 pairs, 384
  matchings, 256 with a late difference, as it must be. The known matching of the pair with 14 wires, two really different networks, is among the 69,120 matchings
  that the program lists for that pair (the last line asks for that number as well); it differs at 1,584 sets of cuts and changes the loops. That pair does not pass through the loop over pairs, where all its matchings
  against all 16,384 sets of cuts would take long, and by the referee's complete search no pair of two different networks with a late difference exists with 8 wires or fewer. An unbalanced bridge is
  reported as having a reversal; and every shape turns up as its own partner. Outputs: [partner_search.txt](partner_search.txt),
  [partner_search_faults.txt](partner_search_faults.txt).
- `sp_no_reversal.py` takes every series-parallel network with up to 8 wires, built from its tree (3,096 networks; parts in a row in every order), with every set of cuts:
  660,914 sets, after which it looks at 2,592,709 currents. 1,726,948 are stopped and none is reversed. Then it draws 60 series-parallel networks for each number of wires
  from 9 to 14 and cuts every set (9 wires) or all single wires, all pairs and 200 random larger sets (10 to 14 wires): 685,943 currents after 114,300 sets of cuts, 333,939
  stopped and none reversed. In all these networks every wire carries current. An unbalanced bridge, sent through the same counting, comes out with reversed currents, after
  the same two single cuts that `exact.py` reports by its own lines. Output: [sp_no_reversal.txt](sp_no_reversal.txt).
- `proof_steps.py` builds the lists p_i from their definition for 1,000 random networks, in which several wires may join two points: 700 as they come, with 3 to 9 wires
  (431 of them with idle wires, 60 with unjoined terminals), and 300 with 7 to 10 wires that were kept because some single cut reverses a current. It compares with the node
  equations: formula (1), together with the currents that are left, for 61,632 sets of cuts; formula (2) for 6,340 single cuts (in 638 more the cut wire has p_i = 0, the formula does not
  exist, and what is checked is that the cut changes no current); equation (4) for 18,173 pairs of wires; and
  step 5 for the same pairs. The larger root occurs in 754 of them, exactly those in which the cut reverses a current, and in none of 21,114 cases does a cut reverse the
  current in a wire whose own cut costs as much or more. Steps 6 and 7 are not tried by this program as steps, since they need two networks; what they conclude is tried by
  `partner_search.py` and `from_two_cuts.py`. Output: [proof_steps.txt](proof_steps.txt).
- `from_two_cuts.py` applies the recipe (the smaller root of (4) for every pair, then step 7) to the numbers after at most two cuts and compares what it gives with the node
  equations, for every set of three or more cuts up to 10 wires and for 400 random sets in each network with 11 or 12 wires: 26,592 sets in 108 random series-parallel
  networks with 3 to 12 wires, and 40,492 sets in 85 random networks with current in every wire and no reversal, 25 of which are not series-parallel. (These are draws; the
  same shape can come more than once.) No value is wrong. Where the recipe should fail it does: in all 60 random networks that have a reversal, and in the seven-wire
  example above as soon as the larger root is taken at any one of its 21 pairs.
  *With a reversal the recipe must fail* (current in every wire assumed), as a referee of the third round showed. The smaller roots s_ij are nowhere above the true r_ij, and
  below it at a pair with a reversal (bracket after (5)). In step 7 take S = all wires and b_i = x_i, the positive numbers of step 6. The expression is then
  2C - sum of x_i x_j s_ij, which is more than 2C - sum of x_i x_j r_ij = 2C - C = C by (6), while the cut of all wires costs exactly C. So the expression has no largest
  value, or one above C. With current in every wire the recipe is therefore right for every set of cuts exactly if no single cut reverses a current. The program tries the
  argument in fractions: the expression is above C in all 60 networks with a reversal and equal to C in all 85 without.
  Its own routine does not look for a largest value. It solves the linear equations that hold at a largest value; where the expression has no largest value, a solution of
  these equations is only a point at which the expression stands still. For the cut of all wires this routine gives a wrong value in only 7 of the 60 networks with a reversal, although for some set of cuts in each of them.
  The reason was found while this was written, and no referee has read it. If the wires of the pairs with a reversal do not by themselves join the terminals, some set X of
  points holds the first terminal and not the second and is left only by wires outside every such pair. The numbers b_k = |p_k| at those wires (with a minus sign where the
  current enters X) and 0 at all others solve the equations of the true table, because the drops of the potential that is 1 on X and 0 outside project onto v. They solve the
  equations of the table of smaller roots as well, because the two tables differ only at pairs of wires where b is 0. And the value they give is the current through those
  wires, which is C. That is the case in 40 of the 60 networks, and in all 40 the routine gives C. That the recipe with one root exchanged must fail is not proved. Output: [from_two_cuts.txt](from_two_cuts.txt).
- `known_pair.py` takes the pair with 14 wires and the pair with 8 wires. In each pair the same wires are idle in both networks (ten of the 14, four of the 8) and no single
  cut reverses a current. The networks agree after every set of at most two cuts and differ after 80 of the 364 sets of three and 1,584 sets of cuts in all (14 wires),
  after 16 of the 56 sets of three and 24 sets in all (8 wires). Each of these sets contains an idle wire and a wire with current, and in both pairs the 16 sets made of
  wires with current alone all agree. The program also counts the sets of cuts that stop one network of a pair and not the other (64 and 8), and the fewest cuts that stop
  each network (two, in all four). Output: [known_pair.txt](known_pair.txt).
- `small_pairs.py` goes through every list of one to four wires (4, 29, 321 and 4,900 lists; idle wires, loose pieces and unjoined terminals
  included; each network comes once for every order of its wires) and asks which lists agree after no cut and after every single cut, wire by wire, without agreeing after
  every set of cuts. With one, two or three wires there are none. With four wires there are two networks, each against itself with two wires exchanged: two paths of two
  wires side by side, and a pair of wires side by side followed by a second such pair. They differ after two cuts. Output: [small_pairs.txt](small_pairs.txt).

Five fresh sessions worked on Statement 3 before this addition was finished, and none of them was given this file. Three sessions of Claude Opus 5.6 got GPT-6's text of the
proof, each after it had judged a list of statements without it. Four of those statements were false on purpose and one repeated a slip in GPT-6's text; all five were
refuted. One session went through the proof line by line. One attacked it with programs of its own and audited four of the five test programs that existed then (all but `from_two_cuts.py`).
One tested the conditions and the remarks around the proof. A fourth session of Claude Opus 5.6 got the statement alone, with no proof, and the task to prove it or to break
it: it proved it, by an argument of the same kind as GPT-6's, and its complete search found no counterexample with at most 10 wires. None of the four found a wrong step.
What they found:

- one wrong sentence in a remark of GPT-6's text that the proof does not use (for which pairs of wires of a bridge D_ij is positive); it is not repeated here;
- six places where that text gives no reason, and a proof for series-parallel networks that is only sketched there; steps 1 to 5 above and the paragraph on series-parallel
  networks give the reasons;
- in the test programs here: no test showed that the search can find a pair that agrees up to two cuts and differs later (added: the network with 8 wires against itself);
  the last line of `partner_search.py` asked for more than Statement 3 says (now it asks for the statement and reports the rest beside it); `proof_steps.py` met only 51
  pairs of wires in which a current is reversed (now 754); the control in `sp_no_reversal.py` did not pass through the counting that it was a control for (now it does, and
  the networks with up to 8 wires are all there are, not a sample); `known_pair.py` printed its reading whatever the numbers were (now only if they are as read). The four
  programs were run again after these changes;
- the two small pairs under "What cannot be left out" and the searches up to 11 wires quoted there. The example with seven wires was found here first; two of the sessions
  found it again and confirm that it is the only one with 7 wires.

A fifth session, of Claude Sonnet 5.6, searched the literature; what it found is under "Known before?".

*The second round, on this text.* When the section on Statement 3 and the programs were written, two more fresh sessions of Claude Opus 5.6 attacked them. They had this
file, the README and the programs, and not GPT-6's text. Each first judged a list of statements; of the fifteen, four were false on purpose, two in each list, and all four were refuted. (One of the two
saved its answers only after it had opened this folder, because a file guard had refused its first command; it reports that its program had fixed them before.) One went
through the proof line by line, with exact tests of its own. The other ran the programs (`partner_search.py` up to 7 wires), held the numbers of this section against the outputs, wrote a complete search
of its own for up to 8 wires, which gives the same numbers of shapes, groups, pairs and matchings as `partner_search.py`, and planted faults in copies of the programs. Neither found a false statement in the
proof or a wrong count in an output. What they found is mended above:

- in the proof: the remark on symmetry in step 6 stood at the wrong half of the sum (it is the table of B that needs it); a short reason or a case was missing in five
  places (why only the true drops have the two properties of step 2; equal roots and i = j in step 5; that 1 - r^2 is positive, and the order of the argument, in the
  bracket after (5); that the parts of an uncut row all conduct; why some r^B_ij is the larger root in the last point of "What the proof gives besides"); and four wordings
  were loose, among them the heading of Statement 3, which said "no cut" where single cuts are meant, and the heading of the list of conditions;
- in this section, sentences that were wrong or said more than the programs do: that `from_two_cuts.py` takes every set of three or more cuts, that Statement 3 alone
  decides the last line of `partner_search.py`, that formula (2) was tried for 6,978 single cuts, that the list of shapes is made in two ways, that only `from_two_cuts.py`
  uses the proof, and that the recipe must fail where there is a reversal (said then without a reason; the third round gave the reason, see the point on `from_two_cuts.py`);
- in `partner_search.py`: the last line did not depend on the counts quoted here, no control passed through the grouping and the loop over pairs, and the sample of dropped
  networks could not show that the first step loses nothing;
- that every partner the search meets is the same network drawn differently, and that the sentence on fewer than four wires stood in no output (now `small_pairs.py`).

*The third round, on the repairs.* Two more fresh sessions of Claude Opus 5.6 then went through what the second round had changed, one the text and the proof, one the
programs. Each first judged five statements, two of them false on purpose, and saved its answers before it opened any file: the four false ones were refuted and the six
true ones confirmed. Neither found a wrong step in the proof or a wrong number in an output, and the first tested the formulas once more with code of its own (936
networks, 23,788 pairs of wires). Of the findings of the second round they judged five mended only in part. What they found is mended above:

- two of the repairs were wrong themselves. A bracket added to step 1 said that the true potentials "do change" after a cut; they may, and after the cut of an idle wire
  they do not. And the text had gone over to saying that it is not proved that the recipe fails where a cut reverses a current; two lines prove it (point on
  `from_two_cuts.py`);
- sentences that had gone stale or said a little too much: which programs the first round audited, what the second referee had run and compared, that "the programs" were
  run again (`known_pair.py` had not changed and was not), a sentence of the README without its condition "current in every wire", two run lines there, the running times
  in `partner_search.py`, and where the two extra demands of the last line come from;
- reasons that were missing for the two numbers of the floating-point argument (70, and the size of the leak's effect);
- in `partner_search.py`: the referee planted 17 faults of its own in copies of the program, and nine left the last line at True. Seven of the nine are caught now, by
  conditions on numbers the output already printed (484 sets for the ten-wire pair, 69,120 matchings for the pair with 14 wires, the number of lists gone through, the size
  of the exact sample, an idle cut in every dropped network with joined terminals, every matching with the same loops) and by a new control for the source;
  `partner_search_faults.py` plants them as faults 7 to 13. Two are not caught and are named in that file: a threshold of 0.02 for a current, which changes no line of the
  output, and a fault made to act only on networks with up to 7 wires, which no control sees because every control has 8 wires or more;
- in `small_pairs.py`: the last line did not ask for the two networks that the text names, nor for the numbers of lists; now it does.

After this round `partner_search.py`, `partner_search_faults.py`, `small_pairs.py` and `from_two_cuts.py` were changed and run again. No referee has seen the state after
these last repairs. That holds in particular for the paragraph on why the routine of `from_two_cuts.py` is often right for the cut of all wires, which is new.


## Known before?

Neither statement is claimed as new. Three web searches on 25 December 2026 (for the sign of this difference under two cuts in series-parallel networks, for rebuilding such a
network from single and double failures, and around the theorem of Shannon and Hagelbarger) found no earlier statement of the sign rule or of the two statements. That is a thin
search, and both results are simple; the sign rule especially may well stand in the older literature on series-parallel networks. A known neighbour is the theorem of Shannon and
Hagelbarger: the resistance between two points is a concave function of the resistances of the wires (as stated in the abstract of V. Anantharam, *An information-theoretic proof
of the Shannon-Hagelbarger theorem*, [arXiv:2312.11404](https://arxiv.org/abs/2312.11404); the original paper was not opened). Bending of that kind does not by itself fix the sign of
D_ij, which is what the rule is about. **Not searched:** OpenAlex, zbMATH, Google Scholar, textbooks, work not in English.

*Added later on 25 December 2026, for Statement 3.* The part about series-parallel networks is old: R. J. Duffin, *Topology of series-parallel networks*, J. Math. Anal.
Appl. 10, 303-318 (1965), [doi:10.1016/0022-247X(65)90125-3](https://doi.org/10.1016/0022-247X(65)90125-3). His Theorem 3 says that a network is of series-parallel type
exactly if it is what he calls confluent, and his Theorem 0 that the direction of the current in one branch, with a battery in another, is the same for all values of the
resistances exactly if the two branches are confluent (read in a scanned copy). A cut wire is a resistance grown without bound, so the paragraph on series-parallel networks
above says nothing new; it proves the case of cuts directly. For Statement 3 itself no earlier statement was found. What was searched: a session of Claude Sonnet 5.6 put 21
questions to web search and to arXiv and opened 13 of the 15 papers it lists as nearest; and here, the titles of 609 of the 637 works that OpenAlex lists as citing Duffin's
paper (8 contain a word for reversal, deletion or failure, none is on this question), two full-text searches of OpenAlex (nothing on this among the first 15 results of
each), and two searches each of GitHub and of Zenodo (for "series-parallel network current reversal edge deletion conductance" and "resistor network indistinguishable
after edge deletions effective conductance": no repository, and nothing on this among the first ten Zenodo records of each). The nearest neighbours that turned up are of another kind: when a symmetric matrix is fixed by its principal minors of small order, as in Urschel, Brunel, Moitra and
Rigollet, *Learning determinantal point processes with moments and cycles*, [arXiv:1703.00539](https://arxiv.org/abs/1703.00539), Proposition 1 (read), where the answer
depends on the cycles of a graph. Nothing there is about currents or cuts. **Not searched:** MathSciNet, zbMATH, Google Scholar, books, the works citing Duffin beyond their
titles, work not in English. The statement is simple enough that it may well be known.

## What is still open

Whether a series-parallel network that is not a bundle can be in a stopping pair for two failures with a partner that is not series-parallel. And, as before, whether any
stopping pair for two failures exists.

*Added later on 25 December 2026.* Statement 3 answers the first question: it cannot. The second stays open, and Statement 3 splits it in two (last point of "What the proof
gives besides"). First: do two networks in which every wire carries current, and which agree up to two cuts, agree after every set of cuts? No exception has at most 8 wires
here, or at most 11 in the referees' searches. If the answer is yes, a stopping pair for two failures must have idle wires. Second: is there a stopping pair for two failures
among the pairs with idle wires? Pairs with idle wires that agree up to two cuts and differ later exist (8 wires, 14 wires), and in both of these some sets of cuts stop
one network and not the other: 8 sets of four cuts in the pair with 8 wires (without 03, 12 and both wires 24 one side conducts nothing and the other 1/4) and 64 sets of six
to nine cuts in the pair with 14. But neither is a stopping pair, because two cuts at a terminal already stop each of their networks (`programs/known_pair.py`).
