# Stopping pairs for two failures: two kinds of pair that cannot occur

**AI-generated (models: GPT-6, by OpenAI, working in Codex, for the proofs; Claude Fable 5.2, by Anthropic, for this write-up and the test programs; Claude Opus 5.6, by Anthropic, as referee; Claude Sonnet 5.6, by Anthropic, for a literature search) and not peer reviewed.**
Added on 25 December 2026. The proofs are GPT-6's; they were worked through again by hand and are written here in other words, so mistakes in the wording are Claude Fable 5.2's.
No person has checked them. Please report mistakes in the issue tracker of this repository.
*Added later on 25 December 2026:* a third statement with a third proof by GPT-6, Statement 3 below. It rules out a kind of pair that contains the first two, so the title now
says less than the file does; it is left as it was. Since then the line above names one more model and says "the proofs" where it said "both proofs".
*Added on 26 December 2026:* a fourth statement by GPT-6, Statement 4 below, with a test that takes one network at a time. It rules out no further kind of pair. It says
where two networks with current in every wire would have to differ, and for single networks the test shows that no partner differs later.
*Added later on 26 December 2026:* a sixth statement, Statement 6 below, written and proved by Claude Fable 5.2 (made by Anthropic); one step of its proof and the idea of
its part on twins are GPT-6's (made by OpenAI), as said there. It rules out no kind of pair. It says when two matched networks agree after every set of cuts, and with it the
open question can be said in other words. (A fifth statement by GPT-6, Statement 5, was added earlier that day and is not named in the lines above.) For Statement 6 one more
model than the line at the top names was used: Claude Haiku 5.5 (by Anthropic) read four of the cited pages.

## What is asked

Networks of equal wires (conductance 1 each) with two terminals; a wire joins two different points. In a pair of networks the wires are matched one to one. Write C for the
conductance between the terminals, C_i for the conductance after wire i is cut and C_ij after wires i and j are cut. Two networks *agree up to two cuts* if C, every C_i and every
C_ij are the same in both, for matched wires. A *stopping pair for two failures* is a pair that agrees up to two cuts although some three cuts stop the first network completely and
no three cuts stop the second. In general, a stopping pair for k failures agrees after every set of at most k matched cuts, while some k + 1 cuts stop the first network and no
k + 1 cuts stop the second. The README, under "Open", says why such a pair would matter. For one failure such pairs exist; for two, none is known. *(Added on 27 December 2026: how far was searched directly, idle wires included, is said in the README under "Open": for two failures there is no stopping pair with at most 10 wires, none with 11 or 12 wires on at most 8 points, and none with 13 or 14 wires on at most 7 points, the terminals counted. From 11 wires on this holds only for networks without parts that hang on a single point. The runs are in [stopping_pairs.txt](stopping_pairs.txt).)*

Here two kinds of pair are ruled out: two series-parallel networks, and a bundle of paths with any partner. Since a pair that agrees after every set of at most k cuts, with k
at least 2, agrees up to two cuts, both statements also rule out these pairs for more than two failures.
*Added later on 25 December 2026:* Statement 3 rules out a third kind: a network in which every wire carries current and no single cut reverses a current, with any partner.
Every series-parallel network is such a network.
*Added on 26 December 2026:* Statement 4 is about the case that Statement 3 leaves open: two networks with current in every wire, each with a cut that reverses a
current. It does not close that case.
*Added later on 26 December 2026:* Statement 5 removes the simplest form of that case: the wires at which two such networks differ are never exactly the wires of one closed
path in each of them.
*Added later still on 26 December 2026, after Statement 5 and the entry on the network with 9 wires, by Claude Fable 5.2 (made by Anthropic):* Statement 6 says when two
matched networks agree after every set of cuts at all: exactly when the same sets of cuts stop both, and exactly when they have the same ways from terminal to terminal. It
closes none of the open questions. It lets the first of them be said in other words. Two new programs, one of them with its help, looked for an exception among networks with long
chains and found none in the families they went through. *(Added on 27 December 2026: the limits of these searches are in the section on Statement 6: the cores have at most 8 wires; Statement 3 had settled most of the rows of resistances beforehand (counted as networks up to redrawing, less than half in the two families with cores of 8 wires); for several families the search rests on one of the two programs alone; and no control sends a known exception through either whole search.)*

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
here about a series-parallel network whose partner is not series-parallel, except for bundles (Statement 2). *(Added on 27 December 2026: this was written when only Statements 1 and 2 stood here. Statement 3 below settles the case: a series-parallel network is in no stopping pair for two failures or for more, with any partner.)*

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
e_i. This space is spanned by W and p_i, which are perpendicular, and v is perpendicular to W. *(Added on 27 December 2026, asked for by a referee: the first sentence of this step is used also when the cut parts the terminals or sets a piece loose. It holds there too. If the terminals are parted, take potential 1 on everything still joined to the first terminal and 0 elsewhere: the smallest sum of squares is then 0, which is the conductance. If the terminals are still joined and a piece is loose, the loose piece can be given one potential throughout: it adds nothing to the sum, and the rest is as before. Step 1 of the proof of Statement 3 says that both cases are covered.)* In the same way W, e_i and e_j span the same space as W, p_i and p_j. So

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
current v_i = <v, p_i> is not zero. Wire i therefore lies in the piece of B that holds both terminals (in any other piece all drops are zero). *(Added on 27 December 2026, asked for by a referee: B is any network, so it has to be said that its terminals lie in one piece. They do: B conducts as well as A, which conducts.)* There, at every point other than the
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
under "What the programs check". *(Added on 27 December 2026: three rounds of referees went through this statement, its proof and its programs before and after it was published; their accounts are under "What the programs check". After the last repairs of the third round no session attacked the programs again; readers of 27 December 2026 read parts of them as published and found one inexact sentence about the controls of `partner_search.py`, which is corrected where it stands. On 27 December 2026 a fresh session went through the statement and its proof as published and found no gap; see "A round of referees on the whole page and its programs" under "What the programs check".)*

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
  program of its own, report none with at most 11 wires; those two searches were not repeated here. *(Added on 27 December 2026: a program of this repository has since gone as far. `programs/pairs_by_paths.py` went through every two networks with at most 11 wires and current in every wire, under every matching, and found no exception; its numbers of networks, groups, pairs and matchings for 8, 9 and 10 wires are those of a referee's program; for 11 wires its numbers of groups, pairs and matchings are its own alone, while its numbers of networks have since been confirmed in other ways (see its entry under "What the programs check"). Statements 4 and 5 below say more about what an exception would have to look like. See "What the programs check" and "What is still open".)*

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

## Statement 4: where two networks with current in every wire can differ, and a test for one network against every partner

*Added on 26 December 2026.* Statement 4, its proof, tests 1 to 4 below, the remark on rows of wires and the first five networks are GPT-6's, received on 25 December 2026. They
were worked through again by hand and are written here in other words by Claude Fable 5.2, which added test 5, the two programs and the searches; mistakes in the wording are
its own. Three fresh sessions of Claude Opus 5.6 refereed GPT-6's text before this section was written, each in a copy with one statement made false on purpose. Each found
its false statement, and none found a wrong step elsewhere; "What the programs check" says what else they found and what they added. Two more sessions of the same model then went through this section and the two programs as first written, each again in a copy with one planted false statement, which each found. What they found besides is corrected here and listed at the end of "What the programs check". No referee has seen the section and the programs as they stand now. *(Added on 27 December 2026: no longer so. On 27 December 2026 a fresh session went through this statement and its proof as published, and two more through `certificates.py` and `pairs_by_paths.py`; see "A round of referees on the whole page and its programs" under "What the programs check".)*

Statement 3 left one case open: two networks, each with current in every wire and each with a cut that reverses a current. Can they agree up to two cuts and differ later?
This section does not answer that. It shows where two such networks would have to differ, and it gives a finite, exact test which, for one network A at a time, can prove
that **no** partner differs from A later, whatever the partner's points and connections.

**The tables h and t.** The notation is that of the proof of Statement 3. Every wire carries current and is directed along it, y_i = v_i/|p_i| is the square root of K_i, and
r_ij = <n_i, n_j>. Put

    u_i = p_i / v_i,        h_ij = <u_i, u_j> = r_ij / (y_i y_j),        q_i = u_i - v/C,        t_ij = <q_i, q_j> = h_ij - 1/C.

(<u_i, v> = v_i/v_i = 1 for every wire, and |v|^2 = C; that gives the last equation.) The diagonal is h_ii = 1/K_i. By (3) the cut of wire i multiplies the current in
wire j by 1 - K_i h_ij, so the cut of i reverses the current in j exactly if h_ij > h_ii. Two networks that agree up to two cuts have the same y, so they have the same table h
exactly if they have the same table r, and then they agree after every set of cuts (step 7). In words: *two such networks can differ after some set of cuts only if for some
two wires the cut of one changes the current in the other by another factor in A than in B.*

Three facts about one network in which every wire carries current.

(a) *t is positive semidefinite.* For any numbers z_i the sum over i and j of z_i t_ij z_j is |sum of z_i q_i|^2, which is not negative. If it is zero, the list
sum of z_i q_i is zero, and then the sum over j of t_ij z_j is zero for every i.

(b) *Potentials.* Put any potentials on the points, at the terminals too, and let g_j be the drop along wire j, in the direction of its current. Then

    sum over j of g_j v_j q_j = 0,        and so        sum over j of t_ij v_j g_j = 0   for every wire i.                 (7)

Proof. v_j q_j = p_j - (v_j/C) v. Let a be the potential of the first terminal minus that of the second. Then g - a v is the drop list of potentials that are equal at the two
terminals, and a constant may be subtracted, so it lies in W. The sum of g_j p_j is the projection of g = sum of g_j e_j onto the lists perpendicular to W; since g - a v lies
in W and v is perpendicular to W, that projection is a v. And the sum of g_j v_j is <g, v> = a C. So the first sum in (7) is a v - (a C/C) v = 0; the product with q_i
gives the second.

(c) *Weights.* With w_i = v_i^2 > 0,

    sum over l of t_il w_l t_lj = t_ij   for all i and j,        sum over l of t_il w_l = 0   for all i,        sum over l of w_l = C.        (8)

Proof. Let Z be the set of lists that are perpendicular to W and to v (the currents that run in closed paths). v_i q_i = p_i - (v_i/C) v is the projection of the unit list
e_i onto Z: p_i is its projection onto the lists perpendicular to W, and (v_i/C) v is the part of p_i along v. For a list c in Z, c = sum of c_i e_i with
c_i = <c, e_i> = <c, v_i q_i>; projecting both sides onto Z gives c = sum over i of <c, v_i q_i> v_i q_i = sum over i of w_i <c, q_i> q_i. With c = q_a, the product with q_b
is the first equation. The sum of w_l q_l = sum of v_l (v_l q_l) is the projection of v = sum of v_l e_l onto Z, which is zero; its product with q_i is the second equation.
The third is |v|^2 = C.

**Statement 4.** Let A and B be networks of equal wires with two terminals and matched wires that agree up to two cuts, and let every wire of A carry current (then every wire
of B does, by step 3). Call a wire *changed* if h^A_ij differs from h^B_ij for at least one other wire j. Then **in A every changed wire lies on a closed path that
consists of changed wires only, and in B as well.** The closed paths are those of the network in question; the two networks may be connected in quite different ways.

*Proof.* Let d_ij = t^B_ij - t^A_ij = h^B_ij - h^A_ij. Its diagonal is zero, because h_ii = 1/K_i in both networks, and d_ij is zero unless i and j are both changed. Suppose
that in A some changed wire i lies on no closed path of changed wires. Let X be the set of points of A that can be reached from one end of i along changed wires other
than i. The other end of i is not in X, or i would lie on such a closed path. Put the potential 1 on the points of X and 0 on all other points of A. A changed wire other
than i has both ends in X or both outside, so its drop is 0; the drop of i is 1 or -1. Put z_j = v^A_j g_j. By (7) for A, the sum over j of t^A_lj z_j is 0 for every wire l. So

    sum over l and j of z_l t^B_lj z_j  =  sum over l and j of z_l d_lj z_j  =  d_ii z_i^2  =  0.

(In the middle sum only pairs of changed wires count, and i is the only changed wire with z not 0.) By (a) for B the sum over j of t^B_lj z_j is then 0 for every l, and
with it the sum over j of d_lj z_j. By the same counting that last sum is d_li z_i, and z_i is not 0 because wire i carries current in A. So d_li = 0 for every l, and
wire i is not changed after all. With A and B exchanged the same argument gives the claim for B. This ends the proof. (It uses that C and every K_i are the same in the two
networks and that every wire carries current; the conductances after two cuts are not used.)

**What follows from it.**

- A pair that agrees up to two cuts and differs later has changed wires (or step 7 would give equal conductances), and they form closed paths in both networks at once,
  under the one matching.
- *Wires that cannot change.* For two wires i and j, equation (4) may leave only one value for h_ij; see test 2 below. Call a wire *free* if for at least one other wire two
  values are left. Only free wires can be changed. So if the free wires of A contain no closed path of A, no wire is changed, and A has the same conductance after every
  set of cuts as every partner that agrees with it up to two cuts.
- *One closed path on each side* (GPT-6). Let S be the set of changed wires, and suppose that in A they form exactly one closed path, and in B exactly one. Then S can be
  split into two groups of at least two wires each such that, in A, the drops of each group, counted with the sense in which the path runs through the wires, add up to
  zero; and every changed wire has the same drop in A and in B. In particular the changed wires cannot be just three wires that form a triangle in both networks, nor just one
  closed path in which no proper part of the drops, so counted, adds up to zero. The proof is at the end of this section. *Added later on 26 December 2026:* Statement 5
  shows that for two networks that agree up to two cuts this case does not occur at all.

**A test for one network against every partner.** Let A be a network in which every wire carries current, and let B be any network that agrees with A up to two cuts. The
table h^B has these five properties:

1. Its diagonal is that of h^A: h_ii = 1/K_i.
2. h^B_ij is h^A_ij or the *other value* 2/K_ij - h^A_ij. (In (4), r_ij = h_ij y_i y_j, and the two roots of (4) add up to 2 y_i y_j/K_ij.) The other value can occur only
   if it is another number and its square is below h_ii h_jj: when the two roots of (4) differ, r_ij lies strictly between -1 and 1 (step 4).
3. t^B = h^B - 1/C is positive semidefinite, by (a).
4. *Sign test.* h^B - h^A is zero, or it has entries of both signs. This is step 6 of the proof of Statement 3, which needs current in every wire of both networks and
   nothing else: the sum of x^A_i (r^B_ij - r^A_ij) x^B_j is zero, and all the x are positive.
5. *Weights test.* The equations (8), with t^B in them, have a solution in which every w_l is positive. The equations are linear in w.

All five tests use only a proposed table and the numbers of A (its C, K_i, K_ij and h^A); none of them needs to know B. So take A alone and list every table that has
properties 1 to 3. There are finitely many, at most two values for each pair of wires, and the list can be made exactly (see the program). If no table on the list, other
than h^A itself, passes test 4 and test 5, then every partner has h^B = h^A, and so **A has the same conductance after every set of cuts as every network that agrees with it
up to two cuts.** For such an A the search over pairs of networks is not needed, and the partner may have any number of points. If a table does pass, nothing follows: a
table with all five properties need not belong to a network.

Tests 1 to 4 are GPT-6's. Test 5 was added here after test 4 left one network undecided (below); one of the referee sessions, which had not seen it, came to an
equivalent set of linear equations by itself. The first equation of (8) is in GPT-6's text too, in another form (a projection applied twice is the projection) and for
another purpose: there it gives a second condition on a pair of networks. What was added here is its use on one table at a time, with the weights as unknowns.

*Rows of wires* (GPT-6). Let A' be A with every wire replaced by a row of q wires. If the test settles A (no table but A's own passes), it settles A'. Reason: A' has the
potentials of A at the old points and a q-th of each drop on every new wire, so C' = C/q, the cut of a new wire acts like the cut of its row, and h' is q times h, repeated
over the rows. Two wires a and b of one row have K_a = K_b = K_ab, and then test 2 leaves h_ab = h_aa as the only value. In a table with properties 1 to 3 the list z that
is 1 at a, -1 at b and 0 elsewhere then gives the sum of z_i t_ij z_j the value 0, and for a positive semidefinite table that makes the rows of a and b equal. Such a table is therefore q times a table X for A, repeated
over the rows, and X has properties 1 to 3 for A (every K of A' is the K of A divided by q). Its differences to the own table have the same signs as those of X. And if
w' solves (8) for the large table, q times the sums of w' over the rows solve (8) for X. So a table other than its own that passes tests 4 and 5 for A' gives one for A.

**What the test finds** (`programs/certificates.py`, output [certificates.txt](certificates.txt)).

- *GPT-6's five networks.* Its report names a recipe (random networks on 8, 9, 10, 12 and 14 points with 12, 14, 16, 20 and 24 wires, no wire straight between the
  terminals and no two wires between the same two points; kept if every point has a wire, every wire carries current, some single cut reverses a current and no two cuts stop the current) and for each size the first network that tests 1 to
  4 settle. Drawn again here from the recipe and its seed, these five networks have 4, 8, 2, 14 and 52 pairs of wires with a reversal and 1, 2, 8, 1 and 1 tables with
  properties 1 to 3, the network's own table included: the numbers of the report. The other tables (one, and seven) fail the sign test, and they fail the weights test as well.
  So each of the five networks, with a current that reverses, agrees after every set of cuts with every partner that agrees with it up to two cuts. With every wire replaced
  by a row of two wires (24 to 48 wires) the program finds four times as many pairs with a reversal and the same numbers of tables, as the remark on rows says.
- *500 more networks,* by the same recipe from another seed. 44 qualify. For 14 of them the network's own table is the only one with properties 1 to 3; for 29 there are
  others, all with changes of one sign only; and for one network with 16 wires there are 60 such tables, of which 56 have changes of both signs, so that the sign test
  alone does not settle it. For that network none of the 59 other tables passes the weights test. So all 44 are settled.
- *Every network with at most 8 wires in which every wire carries current* (1,849 shapes with 2 to 8 wires, among them those that two cuts can stop). For 1,155 the
  network's own table is the only one with properties 1 to 3; for 693 there are others, all with changes of one sign only; and one shape with 8 wires (wires 02, 23, 34, 41,
  02 again, 12 twice and 03, terminals 0 and 1; one pair with a reversal) has two other tables, both with changes of both signs, and both fail the weights test. None is
  left over. Up to 8 wires this was known from the search over pairs (`programs/partner_search.py`); here it shows that the tests are strong enough to see it.

So far the tests have settled every network they were tried on. Whether they settle every network with current in every wire is not known, and the next paragraph says
why that cannot follow from the five properties alone.

**Two tables that pass every test and still differ** (found by a referee session; part 5 of the program). Take seven wires with the drops v = (1, 1, 4/3, 4/3, 1, 1/3, 1/3),
so that C = |v|^2 = 61/9, the list r = (1/4, 1/4, 1/6, 1/6, -3/4, -1/2, -1/12) and the lists s = (1, -1, 1, -1, 0, 0, 0)/2 and s' = (1, -1, -1, 1, 0, 0, 0)/2. All of r, s and
s' have length 1 and are perpendicular to v, and r is perpendicular to s and to s'. Let P be the projection onto the lists spanned by v, r and s, and P' the same with s'
in place of s, and put h_ij = P_ij/(v_i v_j) and h'_ij = P'_ij/(v_i v_j). That is how the table of a network is built, with v, r and s in place of the lists perpendicular
to W. The two tables have the same diagonal and differ in 4 of their 21 other entries, each time by the other value of test 2; t and t' are positive semidefinite; the
differences have both signs; and w_i = v_i^2 solves (8) for both. So h' passes all five tests against h. Computed from the tables as for a network (what a set of cuts takes
from the conductance is one over the smallest value of the sum of z_i h_ij z_j over lists z on the cut wires that add up to 1), all seven single cuts and all 21 pairs of
cuts cost the same in the two, and 4 of the 35 sets of three cuts cost different amounts. Neither table belongs to a network of equal wires: seven equal wires with current
in each conduct 7, if all of them join the terminals directly, and at most 5.5 otherwise, never 61/9. But both have all five properties, and one cut and two cuts cost the same in both. A proof that networks with current in every wire which agree up to two cuts agree later too must therefore use something
about networks that these two tables lack. (The proof of Statement 4 already uses more than the five properties: it puts potentials on the points of B. A referee adds, by an argument that was not checked here, that
these seven lists are the lists of no network even with unequal wires; if so, the example says nothing on whether equal wires are needed.) *(Added on 27 December 2026: the argument is short and has now been checked here. The table of a network of equal wires is built from the projection onto its flows, the lists that are in balance at every point other than the terminals; for wires of unequal resistance the same is done after the entry of each wire is multiplied by the square root of its resistance. Either way the table fixes that projection up to a factor other than 0 for each wire (P_ij = h_ij v_i v_j). So if h were the table of a network with seven wires and current in every wire, the lists spanned by v, r and s would be the flows of that network once the entry of each wire is multiplied by such a factor. Draw the two terminals as one point. If cutting one wire took the drawing apart, no flow would use that wire, and its entries in v, r and s would all be 0. If cutting two wires took it apart, every flow would use the two in a fixed proportion, and their triples of entries would be in proportion. Neither occurs here: the seven triples are (1, 1/4, 1/2), (1, 1/4, -1/2), (4/3, 1/6, 1/2), (4/3, 1/6, -1/2), (1, -3/4, 0), (1/3, -1/2, 0) and (1/3, -1/12, 0). So no cut of one wire or of two wires takes the drawing apart, and at every point that has a wire to another point at least three such wires end, because cutting all of them sets the point apart. The flows of a drawing with 7 wires, p points and c pieces fill 7 - p + c dimensions; three dimensions mean p - c = 4, so at least five points lie in pieces with more than one point, and they need 15 wire ends where 7 wires have 14. The same holds with s' in the place of s, which only exchanges two wires. So the remark stands: neither table is the table of a network with seven wires, whatever the resistances, and the example says nothing on whether equal wires are needed.)*

*Proof of the point about one closed path.* Let S be the set of changed wires and U the set of the others. In each network, take from every q_i with i in S its part in
the span of the q_u with u in U. What this takes from the products <q_i, q_j> is fixed by the products that involve a wire of U, and those are the same in A and in B. So
d_ij, for i and j in S, is also the difference of the products of what is left. Now in one network: a list c in Z is perpendicular to every q_u with u in U exactly if
c_u = <c, e_u> = <c, v_u q_u> = 0 for these u, that is, if c is a current in closed paths that uses wires of S only. Call the set of these lists Z_S. What is left of
v_i q_i is therefore its projection onto Z_S, which is the projection of e_i onto Z_S. If the wires of S form exactly one closed path, Z_S consists of the multiples of the
list s that has s_i = 1 or -1 on the wires of S, by the sense in which the path runs through wire i, and 0 elsewhere; the projection of e_i is (s_i/k) s, with k the number of
wires of S, and the product of what is left of q_i and q_j is s_i s_j/(k v_i v_j). So

    d_ij = s^B_i s^B_j / (k v^B_i v^B_j)  -  s^A_i s^A_j / (k v^A_i v^A_j)        for i and j in S.

The diagonal of d is zero, so v^B_i = v^A_i on S. Let E be the set of wires of S with s^B_i = -s^A_i. Then d_ij is not zero exactly if one of i and j is in E and the other
is not. If E were empty or all of S, d would be zero and no wire would be changed. Around a closed path the drops, counted with the sense of the path, add up to zero: the sum
of s^A_i v_i over S is zero, and so is the sum of s^B_i v_i. Half the sum and half the difference of the two say that the sum of s^A_i v_i over E is zero, and over the rest
of S as well. All v_i are positive, so each of the two groups has at least two wires. (That the changed wires form one closed path when they contain only one is Statement 4:
every changed wire lies on a closed path of changed wires. More generally, the same argument shows that d, which is a difference of two tables of inner products, has at most
as many positive eigenvalues as B has independent closed paths among its changed wires, and at most as many negative ones as A has.)

## Statement 5: the changed wires are not one closed path in each network

*Added on 26 December 2026.* Statement 5 and its proof are GPT-6's, received on 26 December 2026. The proof was worked through again by hand and is written here in other words
by Claude Fable 5.2; mistakes in the wording are its own. Three fresh sessions of Claude Opus 5.6 refereed GPT-6's text before this section was written, each in a copy with
one statement made false on purpose. Each found its false statement, and none found a wrong step elsewhere; one of them tested the steps on every two networks with up to 8
wires, with a program of its own. Two more fresh sessions of Claude Opus 5.6 then refereed this section and `programs/one_path.py`, again each in a copy with one false
statement planted: a wrong denominator in the formula for the inverse of M in step 5, and a wrong count. Both were found. The first proved every step again by hand and found
no gap; it pointed out that a piece with fewer than two points on the closed path cannot occur (now in step 4), that the last point under "What the proof shows besides" said
more than had been shown, and that the program did not test the formula for the inverse of M. The second recomputed every count up to 8 wires with a program of its own, in
which the costs of two cuts come from the node equations, and planted 39 faults in our program: 20 of them left its last line at True, among them two that put wrong quantities
in the place of the costs of two cuts. The program was rebuilt after that (see "What the programs check"). **No referee has seen this section or the program after these
repairs.** *(Added on 27 December 2026: this no longer holds. Later on 26 December 2026 one fresh referee session went through this section as published and another through the program as rebuilt. The first found no wrong step; what it noted stands at the end of this section. The second planted 37 faults in the program, and 25 of them left its last line at True, so that line is weaker than was said; see "A second attack on the program for Statement 5" under "What the programs check". On 27 December 2026 a further session went through the statement and its proof once more; see "A round of referees on the whole page and its programs" under "What the programs check".)*

Statement 4 says where two networks with current in every wire that agree up to two cuts could differ: on closed paths of changed wires, in both networks. The simplest way
for that to happen would be that the changed wires are the wires of one closed path in A and the wires of one closed path in B. The point "One closed path on each side"
above narrows that case. This section rules it out. A *closed path* returns to its first point and passes through no point twice; two wires side by side between the same
two points are a closed path of two wires.

**Statement 5.** Let A and B be networks of equal wires with two terminals and matched wires. Let every wire of A and every wire of B carry current, and let C and every K_i
be the same in both: the same conductance with no wire cut and after every single cut. Nothing is asked about two cuts. Call a wire changed, as in Statement 4, if h^A_ij
differs from h^B_ij for at least one other wire j, and let S be the set of changed wires. Suppose that S is not empty, that in A the wires of S are exactly the wires of one
closed path, and that in B they are exactly the wires of one closed path. Then

    K^A_ij differs from K^B_ij for every two wires i and j for which h^A_ij differs from h^B_ij.

In particular **two networks with current in every wire that agree up to two cuts never have their changed wires on exactly one closed path in each.** With Statement 4: if
such a pair has a changed wire at all, the changed wires contain two or more independent closed paths in A or in B.

GPT-6 stated this for pairs that agree up to two cuts. The form above, pair of wires by pair of wires and for networks that agree after single cuts only, is what its proof
gives, because the proof uses the conductances after two cuts only in its last step; that was noticed when the proof was worked through here. The case of the statement
is not empty. The four wires 02, 21, 03, 31 of the remark "Two cuts" under Statement 3, matched with themselves so that 21 and 31 change places, are such a pair: all four
wires are changed, they are one closed path on both sides, and the cuts of 02 and 21 cost 1/2 on one side and 1 on the other. Among the networks with up to 8 wires there
are 77,824 matchings of this kind (`programs/one_path.py`).

**Proof.** The notation is that of Statements 3 and 4, used for A and for B separately, and every wire is directed along its current. m is the number of wires. Where a
step speaks of one network without naming it, it holds for A and for B.

*Step 1: one more wire.* Add to the network a wire like the others, called wire 0, from the second terminal back to the first. A list for the larger network is written
(c_0, c), with the entry of wire 0 in front. Call a list a *closed current* if at every point as much flows in as out. The lists c perpendicular to W are those that have this
property at every point other than a terminal, and such a list carries <c, v> out of the first terminal and into the second: the sum of c_i v_i over the wires is the sum,
over the points, of the potential times what c carries out of the point, and the potentials of v are 1 and 0 at the terminals. So the closed currents of the larger network are
the lists (<c, v>, c) with c perpendicular to W. A list perpendicular to W is a member of Z plus a multiple of v (Z as in (c) of Statement 4: the closed currents of the network
itself). So the set Y of closed currents of the larger network is spanned by the lists (0, c) with c in Z and by the list (C, v), which is perpendicular to them and has squared
length C^2 + C. For i = 0, 1, ..., m let f_i be the projection onto Y of the unit list of wire i, divided by v_i, where v_0 = 1; and put j_il = <f_i, f_l>. For a wire i other
than 0, the projection of e_i onto Z is v_i q_i ((c) again), so f_i = (0, q_i) + (C, v)/(C^2 + C); and f_0 = (C, v)/(1 + C). With <q_i, q_l> = h_il - 1/C this gives, for wires
i and l other than 0,

    j_il = h_il - 1/(1 + C),        j_i0 = 1/(1 + C),        j_00 = C/(1 + C).                                               (9)

Two more facts. For every y in Y and every wire i, wire 0 included,

    y_i = v_i <y, f_i>,                                                                                                 (10)

because y_i is the product of y with the unit list of wire i, and y lies in Y. And the f_i span Y: a member of Y that is perpendicular to all of them is zero, by (10).

By (9) the table j is fixed by C and h. A and B have the same C and the same h_ii = 1/K_i, and h_il is the same in both whenever i or l is unchanged. So **j_il is the same
in A and in B whenever i = l, and whenever i or l is an unchanged wire or wire 0.** Below, "outer wire" stands for "unchanged wire or wire 0".

*Step 2: what the closed path contributes.* Let S have k wires. Let s^A be the list for the larger network of A that has 1 or -1 at each wire of S, by whether the closed
path, run through in one sense, passes through the wire along its current or against it, and 0 at all other wires; s^B likewise for B. s^A is a closed current, and a closed
current of the larger network of A that is zero at every outer wire is a multiple of s^A, because the wires of S are exactly one closed path. Let N^A be the span of the f^A_a
with a outer. By (10), a member of Y^A is perpendicular to N^A exactly if it is zero at every outer wire, that is, exactly if it is a multiple of s^A. So N^A consists of the
closed currents that are perpendicular to s^A.

Take a wire i of S and split f^A_i into its part in N^A and the rest. The rest is the projection of f^A_i onto the multiples of s^A, which by (10) is (s^A_i/(k v^A_i)) s^A.
The part in N^A is a sum of x_a f^A_a over the outer wires a, with numbers x_a that solve the equations

    sum over the outer wires b of j_ab x_b = j_ai        for every outer wire a,

and its product with the part of f^A_l is the sum over a of x_a j_al (the product of f^A_a with the rest of f^A_l is zero). These equations and this sum contain only numbers
j with an outer wire as one index, which are the same in A and in B; and two solutions of the equations give the same part, since their difference gives a member of N^A that is
perpendicular to N^A. So the same numbers x_a give the part of f^B_i in N^B, and the products of the parts are the same numbers in A and in B: call them rho_il. Hence, for i and
l in S,

    j^A_il = rho_il + s^A_i s^A_l/(k v^A_i v^A_l),        j^B_il = rho_il + s^B_i s^B_l/(k v^B_i v^B_l).                          (11)

For i = l the left sides are equal, so v^A_i = v^B_i for every wire of S; write v_i for it. Let E be the set of wires of S with s^B_i = -s^A_i. (To run through a closed path
in the other sense changes all its signs and none of the products.) By (9) and (11), for i and l in S,

    h^B_il - h^A_il = (s^B_i s^B_l - s^A_i s^A_l)/(k v_i v_l).                                                              (12)

This is not zero exactly if one of i and l lies in E and the other does not, and then it is 2/(k v_i v_l) or -2/(k v_i v_l). An entry h_il with i or l unchanged is the same
in both networks. So **the pairs of wires with different h are exactly the pairs with one wire in E and one wire of S outside E**, and E is neither empty nor all of S, or
no wire would be changed. (This much is the proof of the point about one closed path at the end of Statement 4, done with wire 0.)

*Step 3: a side path joins opposite points.* In the larger network of A let P be a path of outer wires from a point x of the closed path to another point y of it that
has no further point on the closed path. The points x and y cut the closed path into two arcs, with k_1 and k_2 wires, k_1 + k_2 = k. Claim: **k_1 = k_2**.

Send the current 1 along P from x to y and let it return from y to x through the closed path, k_2/k of it through the arc with k_1 wires and k_1/k of it through the arc
with k_2 wires. This list, z^A, is a closed current. Counted in the sense of the closed path (the sense in which the first arc leads from y to x), it is k_2/k at the k_1
wires of the first arc and -k_1/k at the k_2 wires of the second; so its product with s^A is k_1 k_2/k - k_2 k_1/k = 0, and z^A lies in N^A. The wires of P and S contain
two independent closed paths, so the closed currents that are zero at all other wires are the sums of multiples of s^A and z^A, and those of them that lie in N^A are the
multiples of z^A.

Now carry z^A over to B. Write z^A as a sum of x_a f^A_a over the outer wires, and let z^B be the sum of x_a f^B_a, with the same numbers. For every wire i, changed or not,
<z^A, f^A_i> and <z^B, f^B_i> are both the sum of x_a j_ai, which contains only numbers j with an outer index; so they are equal. Then by (10): z^B_i = z^A_i at every wire
i of S, because v_i is the same there; and at an outer wire z^B is zero exactly if z^A is. In the same way every member of N^A is carried to a member of N^B, with the same
entries at the wires of S and zero at the same outer wires, and every member of N^B comes from exactly one member of N^A. (If a sum of x_a f^A_a is zero, the squared length
of the sum of x_a f^B_a is the sum of x_a j_ab x_b, which is the squared length of the first, zero. So the result does not depend on how a member is written as such a sum,
and with A and B exchanged the same holds in the other direction.) Therefore:

- z^B is a closed current of the larger network of B. It is not zero at any wire of P or of S (both arcs have wires, so k_1/k and k_2/k are not zero), and it is zero at
  all other wires.
- The members of N^B that are zero outside the wires of P and S are the multiples of z^B. A closed current of B that is zero outside the wires of P and S is such a member
  plus a multiple of s^B. So in B the wires of P and S contain just two independent closed paths, and each of these wires lies on a closed path of such wires (a closed
  current is zero at a wire that lies on no closed path of the wires at which it is not zero).

In B the wires of S are one closed path. Draw that closed path together into a single point. The wires of P are left, each of them still on a closed path of these wires, with
one independent closed path among them; so they form one closed path (a loop at that point, if P is a single wire), which passes through the point that was the closed path of
S once or not at all. So in B the wires of P form either a closed path that has at most one point in common with the closed path of S, or a path between two different points
of the closed path of S that has no further point on it. In the first case every closed current in the wires of P and S is a multiple of s^B plus a current round the closed
path of P, and the members of N^B among them, which are perpendicular to s^B, are zero at the wires of S; but z^B is not zero there. So the second case holds, and z^B is a
multiple of the current that was described for A at the beginning of this step, now for B: counted in the sense of the closed path of B, z^B has one value at the wires of one
arc and another value, of the opposite sign, at the wires of the other arc, and both arcs have wires.

Counted in the sense of the closed path of A, z^A is the number z^A_i s^A_i at wire i, and z^B, counted in the sense of the closed path of B, is z^B_i s^B_i = z^A_i s^B_i,
which is z^A_i s^A_i for i outside E and -z^A_i s^A_i for i in E. So the numbers z^B_i s^B_i are

    k_2/k at the wires of the first arc outside E,   -k_2/k at those in E,   -k_1/k at the wires of the second arc outside E,   k_1/k at those in E,

and they must be just two different numbers, one positive and one negative. If E is exactly the first arc, all of them are negative; if E is exactly the second arc, all are
positive. In every other case one of the two arcs has a wire in E and a wire outside E, because E is neither empty nor all of S. If it is the first arc, k_2/k and -k_2/k both
occur, the numbers of the second arc must be among them, and k_1 = k_2; if it is the second, the same follows. This proves the claim. The same holds in B.

*Step 4: the pieces beside the closed path.* In the larger network, put two outer wires into the same *piece* if they share a point, or if a chain of outer wires
in which each shares a point with the next leads from one to the other. Different pieces have no point in common. Let a piece contain two different points x and y of the
closed path. A path inside the piece leads from x to y; let x = x_0, x_1, ..., x_r = y be its points on the closed path, in order. The part of the path between two
neighbours in this row is a path as in step 3. So x_1 lies opposite x_0 on the closed path, with as many wires on one side as on the other, and if r were more than 1,
x_2 would lie opposite x_1 and so be x_0; but a path passes through no point twice. So r = 1 and y lies opposite x. Hence **every piece has at most two points on the closed
path, and if it has two, they lie opposite each other.**

**Every piece has two.** Suppose that a piece has at most one point on the closed path. Let R be the set of all wires outside this piece if it is the piece that contains wire
0 (the wires of S and of the other pieces), and the set of its own wires if it is another piece. In both cases R is not empty, wire 0 is not in R, and at most one point
belongs both to a wire of R and to a wire outside R, because a point of a piece that does not lie on the closed path belongs to wires of that piece only. The list (C, v) is a
closed current of the larger network. Its entries at the wires of R, taken alone, are a closed current too: at every point but that one the wires of R are all the wires that
end there or none of them, and what a list carries out of the points adds up to zero over all points, so nothing is left over at that one point either. But the wires of R are
wires of the network itself, and there the entries of v are the drops of its potentials. A closed current that consists of the drops of potentials is zero: the sum of its
squares is the sum, over the points, of the potential times what the current carries out of the point. So no wire of R would carry current, but every wire does. Hence **every
piece has exactly two points on the closed path, and they lie opposite each other.** (The draft of this section showed this for the piece of wire 0 only; that it holds for
every piece was pointed out by a referee.)

*Step 5: the currents in the closed path.* By step 4, k is even, k = 2H, and every piece has two opposite points on the closed path: the piece of wire 0 and D - 1 others, for
some D that is at least 1. Number the points of the closed path 0, 1, ..., 2H - 1 in one sense, so that the piece of wire 0 is at the points 0 and H and the other pieces are
at t_x and t_x + H, with 0 < t_1 < ... < t_(D-1) < H. Put t_0 = 0 and t_D = H. For x = 1, ..., D, *arc x of the first half* runs from the point t_(x-1) to the point t_x and
has l_x = t_x - t_(x-1) wires; *arc x of the second half* runs from t_(x-1) + H to t_x + H and has as many. Let R_x, for x = 1, ..., D - 1, be the resistance of the piece at
t_x between its two points on the closed path, and R_0 that of the piece of wire 0, in which wire 0 counts as a wire like the others. All these are positive.

Take a closed current of the larger network. No piece is attached to the closed path between the two ends of an arc. So, counted in the sense of the numbering, the current is
the same at all wires of an arc: a_x on arc x of the first half, a'_x on arc x of the second. Into the piece at t_x it carries a_x - a_(x+1) at one point and a'_x - a'_(x+1)
at the other, and the two add up to zero; into the piece of wire 0 it carries a_D - a'_1 at the point H and a'_D - a_1 at the point 0. So a_x + a'_x is the same number for
every x. Write

    a_x = theta + b_x,        a'_x = theta - b_x.

Through the piece at t_x flows b_x - b_(x+1), and through the piece of wire 0 flows b_1 + b_D (if D = 1, twice b_1). Among the closed currents with given theta and b the sum
of squares is smallest for the one that passes through every piece as through a network of resistances; for a piece of resistance R through which the amount F flows, the sum
of squares is then R F^2. So the smallest sum of squares is

    k theta^2 + Q(b) + R_0 (b_1 + b_D)^2,        Q(b) = 2 (sum over x of l_x b_x^2) + sum over x = 1, ..., D - 1 of R_x (b_x - b_(x+1))^2.               (13)

Write Q(b) as the sum over x and x' of T_xx' b_x b_x' with a symmetric table T, and the last two terms of the smallest sum together as the sum of M_xx' b_x b_x'. Let "ends"
be the list of D numbers with 1 at the first place and 1 at the last and 0 between (so the single number 2 if D = 1). Then M_xx' = T_xx' + R_0 ends_x ends_x'. Let G be the
inverse table of T, which exists because Q(b) > 0 unless b = 0, and put w_x = G_x1 + G_xD, so that the sum over x' of T_xx' w_x' is ends_x.

*The true current.* (C, v) is perpendicular to every closed current y of the larger network that is zero at wire 0, because such a y is (0, c) with c in Z. Let (C, v) have the
numbers theta^v and b^v. Take any theta and any b with b_1 + b_D = 0, and let y be the closed current with these numbers that has the smallest sum of squares; it is zero in
the piece of wire 0. In the wires of every other piece, v and y both pass as through a network of resistances (v because its entries there are drops of potentials), and the
product of two such currents is R times the product of the amounts they carry. So

    0 = <(C, v), y> = k theta^v theta + sum over x and x' of b^v_x T_xx' b_x.

With b = 0 this gives theta^v = 0. And the list of the numbers (sum over x of b^v_x T_xx') is perpendicular to every b with b_1 + b_D = 0, so it is a multiple of "ends", and
b^v is a multiple of w: b^v_x = c w_x. Every wire carries current, so c is not zero; and every w_x is positive (step 6). Of the two points of the piece of wire 0 take as
point 0 the one for which c > 0 (to take the other exchanges the two halves and changes the sign of c). Then
**the current runs along the numbering in the first half and against it in the second, and v_i = c w_x for a wire i on arc x of either half.** So, with the closed path run
through in the sense of the numbering, s_i = 1 at the wires of the first half and s_i = -1 at those of the second.

*The table.* The projection of the unit list of a wire i onto Y is the member y of Y for which |y|^2 - 2 y_i is smallest. Let i lie on arc x of the first half. Then
y_i = theta + b_x, and by (13) the smallest value is reached where k theta^2 + (sum of M_xx' b_x b_x') - 2 theta - 2 b_x is smallest: at theta = 1/k and at the list b which is
column x of the inverse table of M. For i on arc x of the second half, y_i = -(theta - b_x) (the wire is directed against the numbering), so theta = -1/k and b is again column x
of the inverse of M. The entry of this projection at a wire l on arc x' is theta + b_x' if l is in the first half and -(theta - b_x') if it is in the second. In every case it is

    s_i s_l/k + (inverse of M)_xx'.

Divided by v_i v_l this is j_il. Comparing with (11), and with v_i = c w_x:

    rho_il = (inverse of M)_xx' / (c^2 w_x w_x')        for i on arc x and l on arc x', of either half.                              (14)

The inverse of M is G less a multiple of the products w_x w_x':

    (inverse of M)_xx' = G_xx' - R_0 w_x w_x' / (1 + R_0 (w_1 + w_D)),

as one finds by multiplying with M (w_1 + w_D is the sum of ends_x w_x; for D = 1 it is 2 w_1). So rho_il = G_xx'/(c^2 w_x w_x') less a number that does not depend on the two
wires, and

    rho_ii - rho_il = (G_xx w_x' - G_xx' w_x)/(c^2 w_x^2 w_x').                                                             (15)

*Step 6: two inequalities for the table T.* T has positive numbers on its diagonal, the numbers -R_x beside the diagonal (at the places x, x+1 and x+1, x), zeros elsewhere,
and the sum of row x is 2 l_x > 0. (a) *If the sum over x' of T_xx' u_x' is a list phi with no negative entry and not all entries zero, then every u_x is positive.* Let x be a
place where u is smallest. In row x the numbers beside the diagonal are not positive and the u there are at least u_x, so phi_x is at most (sum of row x) u_x = 2 l_x u_x,
and u_x is not negative. If u_x were zero, the two sides could be equal only with phi_x = 0 and u = 0 at the neighbours of x; going on from neighbour to neighbour, u would
be zero everywhere and phi with it. So every G_xx' is positive (take for phi a unit list), and every w_x. (b) *For two different places x and x': G_xx w_x' > G_x'x w_x.* Put
u_y = w_y - (w_x/G_xx) G_yx. Then u_x = 0, and the sum over y' of T_yy' u_y' is ends_y at every place y other than x. Let x' be larger than x (otherwise read the places in the
other order). Because u_x = 0, the numbers u_y with y > x satisfy the same kind of equations with the table T cut down to the places beyond x, whose rows have sums at least as
large, and with a right side that has no negative entry and is not zero at the last place. By (a) they are positive. So u_x' > 0, which is (b). By (15):

    rho_ii - rho_il > 0 if i and l lie on arcs with different numbers,        rho_ii - rho_il = 0 if they lie on arcs with the same number.          (16)

*Step 7: a pair with different h and the same cost for two cuts.* Let i and l be two wires with different h, so both lie in S, and suppose that the cut of both costs the same
in A as in B: K^A_il = K^B_il = L. Equation (4) holds for every two wires of a network with current in every wire. Divided by K_i K_l, and with h for h_il = r_il/(y_i y_l)
and h_ii = 1/K_i, it reads

    L h^2 - 2 h + h_ii + h_ll - L h_ii h_ll = 0.

The coefficients are the same in A and in B, and h^A_il and h^B_il are different, so they are the two roots. Their mean is 1/L, and the square of half their difference is
1/L^2 - (h_ii + h_ll)/L + h_ii h_ll = (h_ii - 1/L)(h_ll - 1/L). By (9), (11) and (12) their mean is also rho_il + 1/(1 + C); call it mu; and half their difference is
1/(k v_i v_l) or its negative. By (9) and (11), h_ii = rho_ii + 1/(k v_i^2) + 1/(1 + C). So

    (rho_ii - rho_il + 1/(k v_i^2)) (rho_ll - rho_il + 1/(k v_l^2)) = 1/(k v_i v_l)^2.                                          (17)

Now use steps 5 and 6 for one of the two networks, say A: its arcs, and (16), in which rho and v are the numbers that A and B share. If i and l lie on arcs with different numbers, both differences of rho are positive by (16), and the left side of (17) is larger than the right. If they lie on arcs with the
same number, v_i = v_l and both differences are zero, so h_ii = h_ll = mu + 1/(k v_i^2), and that is the larger of the two roots mu + 1/(k v_i^2) and mu - 1/(k v_i^2). So in one
of the two networks h_il = h_ii = h_ll, that is, <u_i, u_l> = |u_i|^2 = |u_l|^2. Then u_i = u_l, the lists p_i and p_l are multiples of each other, and by (1) the cut of both
wires costs what the cut of one costs: L = K_i = 1/h_ii. But 1/L = mu, and mu is smaller than h_ii. Both cases are impossible. This ends the proof.

**What the proof shows besides.** For two networks with current in every wire that agree after every single cut and whose changed wires are one closed path on each side
(such pairs exist, see above), in each of the two networks:

- the closed path has an even number of wires, and the two terminals lie in one piece of unchanged wires, wire 0 added, that touches the closed path at two opposite points;
- every other piece of unchanged wires touches the closed path at two opposite points as well (with fewer its wires would carry no current, step 4);
- the current runs along the closed path in one half and against it in the other, the halves being those between the two points of the piece with the terminals; the pieces
  cut each half into arcs, all wires of an arc carry the same current, and so do the arcs with the same number in the two halves;
- two changed wires lie on arcs with the same number in A exactly if they do in B, by (16), because the numbers rho are common to the two networks; so a half is cut into
  as many arcs in A as in B, with as many wires in each;
- the currents in the changed wires are the same in A and in B, and the tables h differ only through the set E of wires that the closed path of B passes in the other
  sense than that of A, by (12). The order of the wires along the closed path can differ as well: for the six wires in two rows of three, with the rows 0, 1, 2 and 3, 4, 5
  in A and 1, 0, 3 and 2, 4, 5 in B, E consists of the wires 2 and 3, and the wires 0 and 1 have changed places.

Among the 77,824 matchings of this kind with up to 8 wires the closed path has 4, 6 or 8 wires; in 77,496 of them the piece with the terminals is the only piece, in 280 there
is one more and in 48 there are two more.

**What is observed beyond the statement.** In Statement 5 the changed wires are one closed path. The program counted the same thing without that condition. Among all networks
with current in every wire and up to 8 wires there are 485,182 matchings that agree after every single cut and have different tables h; they have 4,692,400 pairs of wires with
different h, and for every one of these pairs the cut of both wires costs different amounts on the two sides. (Two referees found the same with programs of their own. One
counted one matching for each class under the symmetries of the two networks, and so 132,752 such pairs of wires; the other counted all 4,692,400, with the costs of two cuts
taken from the node equations.) If that held for all networks with current in every wire, the first question under "What is still open" would be answered: two such networks
that agree up to two cuts would have the same table h and so agree after every set of cuts. It cannot follow from the five properties of Statement 4 alone: in the two tables
for seven wires there, all 4 pairs with different h cost the same. In all 485,182 matchings the changed wires contain as many independent closed paths in the one network as in
the other (up to 6); that, too, is only observed.

*Added later on 26 December 2026, after a fresh referee session (Claude Opus 5.6, made by Anthropic) had gone through this section and the count had been taken one wire
further.* Three things. The counts of matchings in this section take every ordered pair of networks: a matching between two different networks is counted twice, once with each
of them as A, and a matching of a network with itself once. That holds for the 77,824 above as well; the one exception is the 132,752 of the first referee, who counted one
matching for each class under the symmetries. With every matching taken once, the numbers of this paragraph are 414,160 matchings and 4,255,472 pairs of wires (a short count
of ours and the program of the session just named agree on both; that program gives 71,904 in place of the 77,824, which was not repeated here) *(added on 27 December 2026: a referee of this date got all three numbers, 414,160, 4,255,472 and 71,904, with a program and a list of networks of its own)*. The same session noted two
things that the example with six wires above leaves unsaid: where the terminals are (at the two points where the two rows meet), and that the set E is fixed only up to the
rest of the closed path, because the sense in which a closed path is run through is free; with the other sense E consists of the wires 0, 1, 4 and 5. And the observation ends
with 8 wires. With 9 wires there are pairs of wires with different h for which the cut of both costs the same on the two sides; the network is in the last entry under "What is
still open".

## Statement 6: two matched networks agree after every set of cuts exactly if they have the same ways

*Added later on 26 December 2026 by Claude Fable 5.2 (made by Anthropic). The argument for the last step of the proof (3 gives 1) is GPT-6's (made by OpenAI, working in
Codex), from its answer of 26 December 2026 to a request for a second program, and so is the idea of the part on twins; the rest and all the wording are Claude Fable 5.2's.
What referees did with this section is said at its end.*

Statements 1 to 4 are about pairs of networks that agree up to two cuts, and Statement 5 asks for agreement after single cuts only. This section says what it means to agree
after *every* set of cuts. It needs no assumption about idle wires, and it holds for wires of any positive resistances r_e, not only for equal wires.

Some words first. A *way* is a path from terminal to terminal that passes no point twice, taken as the set of its wires (the proof of Statement 2 calls it a route). A set of
cuts *stops* a network if the terminals are apart without it, so that nothing is conducted. Give every wire a direction once and for all; a current that runs against it counts as negative. A *flow* is a pattern of currents in the wires, of any strength, with as much
coming in as going out at every point but the terminals; its *strength* is what leaves the first terminal, and a *circulation* is a flow of strength 0. For two flows write
<f, g> for the sum of r_e f_e g_e over the wires; <f, f> is the *heat* of f. As in the section on Statement 3, K_S = C - C_S is what the set S of cuts costs.

**Least heat.** If the network conducts, the current I of one unit is the flow of strength 1 with the least heat; only one flow has the least heat; and that heat is the
resistance between the terminals. For r_e I_e is the drop of potential along wire e. So for a circulation z the sum <I, z> is the sum, over the points, of the potential
times what z carries away from the point, and z carries nothing away from any point: <I, z> = 0. Hence the heat of I + z is the heat of I plus the heat of z. And <I, I> is
the sum over the wires of drop times current, which is the drop between the terminals times one unit. This is Thomson's principle; a proof also stands in Doyle and Snell,
*Random walks and electric networks*, section 1.3.5 (arXiv:math/0001057).

**Statement 6.** Let A and B be networks with two terminals in which every wire has a positive resistance, and let their wires be matched one to one so that matched wires have
the same resistance. Then the following three say the same:

1. A and B have the same conductance after every set of matched cuts;
2. the same sets of cuts stop A and B;
3. the ways of A are matched with the ways of B: a set of wires is a way of A exactly if the matched set is a way of B.

*Proof.* **1 gives 2.** A set of cuts stops a network exactly if the conductance after it is 0.

**2 gives 3.** A set of cuts stops a network exactly if it meets every way: if the terminals are still joined after the cuts, a path between them is left, and a path can be
shortened until it passes no point twice. Call a set of wires *safe* if it meets every set that stops the network. A set that contains a way is safe: a stopping set that
missed it would leave that way whole. And a safe set contains a way. For suppose a set X of wires contains none. Let P be the set of points that can be reached from the first
terminal along wires of X; the second terminal is not in P. The wires with exactly one end in P stop the network, because every way leaves P. None of them is in X, because a
wire of X at a point of P leads to a point of P. So X misses a stopping set and is not safe. (If the network has no way at all, the empty set stops it and no set is safe.) So
the safe sets are the sets that contain a way, and the safe sets that contain no other safe set are exactly the ways, since no way contains another way: a path that passes
no point twice falls apart when any one of its wires is taken out. The safe sets are named by the stopping sets alone, and by 2 these are matched.

**3 gives 1.** Take first the case that nothing is cut. If A has no way, B has none, and neither conducts. Otherwise let I be the current of one unit through A. It runs from
higher to lower potential, so it runs in no circle, and it can be split into ways: shares l_W > 0 that add up to 1, one for each way W of a list, such that every listed way
follows the current in each of its wires, and the current in a wire is the sum of the shares of the listed ways through it. (Start at the first terminal and follow wires that
still carry current, always downhill in potential. The walk cannot end before the second terminal, because as much runs out of every other point as into it, and it passes no
point twice, because it goes downhill. Take off the smallest current met along it as the share of that way; at least one more wire is then empty. Repeat with what is left
until nothing leaves the first terminal. What is left then runs downhill and is conserved at every point, so it is nothing.) Now send the share l_W along the matched way of
B, from the first terminal of B to the second, for every listed W. Together the shares are a flow of strength 1 in B. In a wire of B shares may run against each other, so the
wire carries at most the sum of the shares through it, which is what its matched wire carries in A. Matched wires have the same resistance, so this flow has no more heat than
I. By the paragraph on least heat the resistance of B is at most that heat, and the heat of I is the resistance of A; by the same argument with A and B exchanged the two
resistances are equal. After a set S of cuts the ways of A that are left are the ways of A that avoid S, and they are matched with the ways of B that avoid the matched cuts.
So the argument applies to the two cut networks. ∎

**What follows.**

- *Pairs that differ are stopped differently.* If two matched networks conduct differently after some set S of cuts, there is a set of cuts that stops one and not the other,
  and it can be chosen to contain S (Statement 6 for the two networks after the cuts S). *(Added on 27 December 2026, asked for by a referee: "two matched networks" means matched as in Statement 6, so that matched wires have the same resistance. Without that the sentence is false: a single wire of resistance 1 and a single wire of resistance 2 between the terminals conduct differently with nothing cut, and the same sets of cuts stop both.)* It may have to be larger than S. In the pair with 8 wires (section on Statement 3,
  "Current in every wire of A"; see also "What is still open") the two sides conduct differently after 16 sets of three cuts and after 8 sets of four, and the sets that stop one side only are those 8 sets of four. (In the pair with 14
  wires 64 sets stop one side only.)
- *Which matchings keep everything.* Call a matching between two networks a *redrawing* if matched wires have the same resistance and the ways are matched. Drawing a network
  again with other names for its points, each wire matched with itself, is one; so is turning a part round between its two end points, with no terminal inside it (README, end
  of "Why it happens"). By Statement 6, among the matchings in which matched wires have the same resistance, the redrawings are exactly those that keep the conductance
  after every set of cuts. Between networks of equal wires the condition on the resistances holds for every matching, so there the
  redrawings are exactly the matchings that keep the conductance after every set of cuts. (With unequal wires a matching can keep every conductance and still change resistances:
  two wires in a row with resistances 1 and 2, matched crosswise.)
- *The first open question in other words.* "Do two networks with current in every wire that agree up to two cuts agree after every set of cuts?" asks whether, between
  networks of equal wires with current in every wire, every matching that keeps C and the costs of one and two cuts is a redrawing. Said for one network at a time: among such
  networks, do C and the costs of every one and every two cuts, wire by wire, fix which sets of wires are the ways? This is the same question, not a stronger one. What it
  changes is the search: a program that looks for an exception no longer needs the cost of every set of cuts, only the ways.
- *What `programs/pairs_by_paths.py` found, read again.* Up to 11 wires no two networks with current in every wire agree up to two cuts and differ later, under any matching.
  By Statement 6 every matching under which two such networks agree up to two cuts is a redrawing: up to 11 equal wires, two networks with current in every wire that agree up to two cuts have the same ways, and
  are in that sense one network drawn twice.
- *Two older theorems.* Add a wire between the terminals; a way together with that wire is then a closed path through it, and every closed path through it arises so. A
  theorem of Lehman (1964) says that in a connected matroid the circuits through one element tell it from every other matroid on the same elements. For a network in which every wire lies on a way that reads: the ways fix which sets of
  wires are closed paths of the network with the added wire. And Whitney's theorem on 2-isomorphic graphs (1933) says when two graphs without lone points have the same closed
  paths under some matching of their wires: exactly when one arises from the other by turning parts round between two points, by joining two separate pieces at a point, and by
  taking a graph apart at the points that alone hold two of its parts together. We read both in later papers and not in the originals: Lehman's as it is cited in the
  introduction of Knauer, Montejano and Ramírez Alfonsín, *How many circuits determine an oriented matroid?* (arXiv:1407.7388), Whitney's as Theorem 1.1 of Chen, DeVos, Funk
  and Pivotto, *Graphical representations of graphic frame matroids* (arXiv:1403.7733). Together they suggest that a redrawing between two networks in which every wire lies on
  a way is always a chain of parts turned round. We have not worked that out (Whitney's theorem as we read it speaks of some matching, not of a given one), and nothing on
  this page rests on it. A referee of the second round tried it on every network with up to 5 named wires in which every wire lies on a way (3,069 networks, 565 different sets
  of ways): networks with the same ways were always joined by a chain of turned parts. *(Added on 27 December 2026: the 3,069 tells the two terminals apart, so that a network and the same network with its terminals exchanged count as two unless the exchange gives the same network again. Counted once, as the shapes are elsewhere on this page, they are 1,537; the number of sets of ways is 565 either way. Three sessions of 27 December 2026, each with a program of its own, got these numbers and the 3,069 again: a reader, the session that judged its findings, and one that read this addition. We did not repeat the count.)*

**Twins.** The search below goes through networks with long chains, and for that it needs one more fact. Call two wires with current *twins* if the cut of both costs what
the cut of either costs alone: K_ij = K_i = K_j. Wires that follow each other in a chain are twins; so are a wire before two wires side by side and a wire after them. For two
wires i and j with current, in a network of any positive resistances, the following four say the same:

- (a) i and j are twins;
- (b) every flow has the same size in both: f_j = f_i for every flow f, or f_j = -f_i for every flow f;
- (c) i and j lie on exactly the same ways;
- (d) with the two terminals joined into one point, the network is in more pieces without the two than with them.

*Proof.* **a gives b.** If the cut of i stops the network, then K_i = C, so K_j = C and the cut of j stops it too; a wire whose cut parts the terminals carries the whole
strength of every flow, so (b) holds. Otherwise the network without i has a current of one unit; write it I + a. Then a is a circulation with a_i = -I_i, which is not 0. By
the paragraph on least heat, used for the network without i, <I + a, z> = 0 for every circulation z with z_i = 0; and <I, z> = 0; so <a, z> = 0 for those z. Because
K_ij = K_i, cutting j as well does not raise the least heat; since only one flow has the least heat, I + a has nothing in j, so a_j = -I_j. In the same way the network without
j has the current I + a', with a'_j = -I_j, a'_i = -I_i, and <a', z> = 0 for every circulation z with z_j = 0. The circulation a - a' is 0 in i and in j. So
<a, a - a'> = 0 and <a', a - a'> = 0, hence <a - a', a - a'> = 0 and a' = a. Now take any circulation z. The circulation z - (z_i/a_i) a is 0 in i, so
<a, z> = (z_i/a_i) <a, a>; in the same way <a, z> = (z_j/a_j) <a, a>. Hence z_j = t z_i with t = a_j/a_i = I_j/I_i. Every flow is a multiple of I plus a circulation, so
f_j = t f_i for every flow f. One unit sent along a way through i is a flow of size 1 in i and of size 0 or 1 in j (there is such a way: i has current, and the current splits
into ways, as in the proof of Statement 6). So t is 1 or -1.

**b gives d.** Join the terminals into one point and call the result G'. One unit sent round a closed path of G' is a flow, because such a path is a closed path of the network
or a way. If the two ends of j were still joined in G' without i and j, that connection and j would make a closed path of G' through j and not through i: a flow of size 1 in j
and 0 in i. So without i and j the two ends of j are apart, and G' is in more pieces than before.

**d gives c.** Each of i and j lies on a way, so on a closed path of G', and G' does not fall apart without one of them alone. So in G' without i the wire j joins two parts
that nothing else joins. Let P be the points that can be reached from one end of j in G' without i and j. The wires of G' with exactly one end in P are then j and, at most, i;
and i is one of them, because otherwise j would be the only wire between P and the rest and could lie on no closed path. A closed path of G' that leaves P comes back, and it
has only i and j for that. So every closed path of G', and so every way, contains both or neither.

**c gives a.** The ways that avoid i are the ways that avoid j. So in the network without i the wire j lies on no way and carries no current, and cutting it as well changes
nothing: C_ij = C_i. In the same way C_ij = C_j. ∎

**Classes and the core.** From here on let every wire have current. By (c) the wires fall into *classes* of twins. Three things follow.

- By (a) the classes can be read from the costs of one and two cuts. So a matching that keeps those costs carries every class onto a class with as many wires.
  (Single cuts are not enough. In the network 02, 21, 03, 31 of the remark "Two cuts" in the section on Statement 3 each of the four wires costs 1/2, and the classes are 02 with 21 and 03 with 31.)
- By (c) a way that avoids one wire of a class avoids the whole class. So after a set of cuts the ways that are left are the ways left after cutting every class that the set
  meets; the wires left over from those classes lie on none of them and carry nothing. *What a set of cuts costs depends only on the classes it meets.*
- For every set of classes cut, the network costs what its *core* costs: one wire for each class, with the resistances of the class added up, and the other wires of the
  class shrunk to points. For shrinking a wire to a point (its two end points become one point; if neither is a terminal, their two conditions become one condition, the sum
  of both; if one is a terminal, the new point is that terminal) turns the flows of a network into the flows of the smaller one, each with its value in that wire left out,
  and keeps the strength; and every flow of the smaller network comes from exactly one flow of the larger, because the condition at an end of the wire that is no terminal
  says what the wire carries. By (b) a flow is fixed by its value in one wire of each class,
  and its heat is the sum over the classes of that value squared times the added resistances of the class. And the resistance after a set of classes is cut is the least heat of
  a flow of strength 1 that is 0 in those classes, in the network and in its core alike. (Nothing goes wrong while the wires are shrunk: no wire comes to join a point to
  itself, and the terminals stay apart. By (b) a closed path through a wire passes through all its twins, so a closed path with at most one kept wire on it would lie inside
  one class, and then inside a way; and a way contains the kept wire of every class it meets.) The core has current in every wire, and by (b) it has no twins.

So for networks of equal wires the first open question is the same question for networks with current in every wire and without twins whose wires have whole-number
resistances, under matchings that keep the resistances. One way round, shrink the classes to single wires: a matching that keeps C and the costs of one and two cuts carries
classes onto classes with as many wires, so it gives a matching of the cores that keeps the resistances, C and the costs of one and two cuts, and if it changes the cost of
some larger set, so does the matching of the cores. The other way round, draw a wire of resistance r as r equal wires in a row and match the rows wire by wire, in any order.

The idea of this part (flows; twins as wires in which every flow has the same size; one wire kept for each class) is GPT-6's, from its answer of 26 December 2026, in which
every wire was taken to have current; its text is not part of this repository. The proof as it stands here was written by Claude Fable 5.2.

**The search in chains: what the programs do.** *(Added with this section by Claude Fable 5.2, which wrote the five programs named here.)* A *family* (MC, R) is every
network of equal wires with current in every wire that has at most MC classes of twins and at most R wires in a class. By the part on classes it is searched as every *core
shape*, a shape in which every wire lies on a way and no two wires lie on exactly the same ways, with at most MC wires, and on it every *row* of whole-number resistances from
1 to R, one for each wire. (`chains.py`, `same_ways.py` and their stored outputs use other words: "lengths" are these resistances, "cores" are core shapes, "networks" are rows, except that
"different networks" are networks up to redrawing, "classes of wires in a row" are classes of twins, and "classes of networks" in the outputs of `chains.py` are the groups of
rows of its table below.) A row that leaves a wire without current is counted as idle and left out; in a row that is kept no two
wires are twins, by (c). The core shapes are taken from the list of shapes built by adding paths that `programs/pairs_by_paths.py` uses (see "What the programs check"):
1, 1, 2, 4, 11, 30 and 93 of them with 1 to 7 wires. One network of equal wires appears as several rows: a redrawing of a core shape onto itself can turn a row of resistances
into another row, and some core shapes are redrawings of others (the 142 core shapes with up to 7 wires are 97 up to redrawing). So the programs count rows and,
apart from them, different networks: two rows are *the same network* if a redrawing leads from one to the other. The numbers of different families cannot be added, because
families overlap.

`programs/chains.py MC R` is the first program. It takes costs as sums over spanning trees in whole numbers. For every row it sorts the core wires by resistance, by the cost
of their single cut and by the sorted list of their costs of two cuts (each taken with the resistance and the single cost of the other wire). It tries every order that this
leaves open, which is every exchange among wires alike in all three, and keeps the orders that make the table of costs of two cuts smallest. A matching that keeps the
resistances and the costs of one and two cuts carries the kept orders of one row onto the kept orders of the other, so no such matching is lost. Under every kept order the
program takes the whole table of costs, all 2^m sets of core wires, and an exception shows as two different whole tables under one table up to two cuts; tables are stored as
digests of 128 bits. *(Added on 27 December 2026: two different whole tables with the same digest would hide an exception. The opening comment of the program puts the chance of that at about 1 in 2^128 for each pair compared, so "no exception" in its output is exact up to such an accident.)*
Four controls run first: the network with 9 wires (terminals 0 and 1, wires 02, 23, 34, 05, 05, 05, 41, 51 and 45; see "What is still open") as a core with 7 wires; the costs
from spanning trees against the node equations of the network with its chains written out, for that network and three other small ones and every set of up to three core wires (147 comparisons); a made-up exception, which the record must notice (that tests
the record and not the search); twins on four small networks. A control run over all networks with at most 7 wires in all (`python chains.py 7 7 7`, output [chains_7_7_7.txt](chains_7_7_7.txt)) gives the numbers of
`pairs_by_paths.txt` for 1 to 7 wires (with 7 wires: 349 shapes, 198 groups and 817 ordered pairs of shapes with a matching; there a group is a set of shapes with the same lists of costs, in
the table below it is a set of rows that such matchings join). The five programs of this section write
their outputs beside themselves, in `programs/`; the stored outputs lie in the top folder. Stored runs:

  | family | wires at most | rows with current in every wire | rows with an idle wire (left out) | groups of rows under matchings that keep one and two cuts | maps of a row onto itself that keep one and two cuts | exceptions | time |
  |---|---|---|---|---|---|---|---|
  | (5,4) | 20 | 12,308 | 128 | 2,836 | 27,088 | 0 | 21 s |
  | (7,4) | 28 | 1,635,504 | 23,524 | 219,030 | 4,535,176 | 0 | 11,244 s |
  | (6,6) | 36 | 1,480,098 | 10,776 | 214,335 | 2,718,648 | 0 | 1,710 s |
  | (5,10) | 50 | 1,139,330 | 2,780 | 194,622 | 1,553,980 | 0 | 2,352 s |

  ([chains_5_4.txt](chains_5_4.txt), [chains_7_4.txt](chains_7_4.txt), [chains_6_6.txt](chains_6_6.txt), [chains_5_10.txt](chains_5_10.txt); one process at the lowest priority on a machine busy with other work, so the times
  say little. The runs were made with the working copy of the program, which differs from the published file in two lines of the opening comment and in where it looks for
  the other programs.) An exception
  would be a matching that keeps C and every cost of one and two cuts and changes the cost of a larger set. The run for (8,3), also in the plan, had not ended when this was written. *(Added on 26 December 2026: it has ended; see "The last runs of the plan" at the end of this section.)*

`programs/same_ways.py MC R` is the second program and uses Statement 6. It counts **a**, the rows with current in every wire; **b**, the different networks among them (every row gets a name that two rows share exactly if a redrawing leads from one to the other: the set of ways written in the
numbering of the core wires that makes it smallest, its *canonical form*, and then the smallest row of resistances over the numberings that give this form); the values of **f**, a number of 64 bits made only from C,
the resistances and the costs of one and two cuts, so that no numbering of the wires changes it; **c**, the redrawings of a row onto itself, summed over the rows; and **s**,
the maps of a row onto itself that keep the resistances and the costs of one and two cuts, summed. A matching that keeps the resistances, C and the costs of one and two cuts
keeps f, and so does every redrawing; so f is one number for each network. If f takes b values, different networks have different f, and two rows with the same f are
the same network. If moreover s = c, every map of a row onto itself that keeps one and
two cuts is a redrawing. Both together: every matching between two rows of the family that keeps the resistances, C and the costs of one and two cuts is a redrawing, and by
Statement 6 it keeps every cost. (A matching from X to Y gives f(X) = f(Y), so there is a redrawing from Y back to X; the matching followed by it is a map of X onto itself
that keeps one and two cuts, hence a redrawing; so the matching is one.) For the networks of equal wires behind the rows, a matching that keeps one and two cuts keeps the
resistances of the core wires by itself, because classes go onto classes with as many wires. Two different networks that got the same f by an accident of the 64 bits would
lower the number of values, which shows as a failure and never as a pass. For s the program tries every renumbering p of the core wires, but only on the rows of resistances
that p keeps, those that are constant on the cycles of p: R(R+1)...(R+m-1) rows for a core shape with m wires, all renumberings together. The costs come from spanning trees
by deletion and contraction, a different computation from the one in `chains.py`; the two programs share the list of shapes and, for their controls only, the solver of the
node equations (`programs/exact.py`), and nothing else.

Seven controls run before every family: C and the costs of one and two cuts against the node equations on 513 rows (every core shape with up to 4 wires with every row of resistances up to 3, and
three rows on each core shape with 5 and with 6 wires); the network with 9 wires by hand; a bridge (4 ways, 4
redrawings onto itself); the 8 wires with idle wires of `programs/known_pair.py`, where 96 maps keep one and two cuts and 64 of them are no redrawings, all of which must be
found; the network with 9 wires, where 24 maps keep the resistances and every single cut, 18 of them no redrawings, and the cuts of two leave 6 and 0, with the fast count of such maps held
against a count that tries every renumbering, in 6 rows of resistances; the two networks with 14 wires of `programs/known_pair.py`, which agree up to two cuts and differ later and so must get the same
f, also after a renumbering, and be reported; and one changed cost, which must change f. In every run two things are worked out a second time for every core shape, without resistances, from its spanning trees with the terminals
apart and with the terminals joined, in place of its ways, and must come out the same: which core shapes are redrawings of each other, and the redrawings of each core shape
onto itself. And twins in the sense of (d) are compared with twins in the sense of (c) on every shape of the list; the costs of (a) are not worked out for that, so (a) rests on the
proof and on `twins.py`. Stored runs:

  | family | wires at most | core shapes (different ones) | a: rows with current in every wire | rows with an idle wire (left out) | b = values of f: different networks | c = s | time, controls included |
  |---|---|---|---|---|---|---|---|
  | (5,4) | 20 | 19 (17) | 12,308 | 128 | 2,836 | 27,088 | 185 s |
  | (6,4) | 24 | 49 (39) | 133,500 | 1,816 | 22,768 | 339,352 | 257 s |
  | (7,4) | 28 | 142 (97) | 1,635,504 | 23,524 | 219,030 | 4,535,176 | 744 s |
  | (6,6) | 36 | 49 (39) | 1,480,098 | 10,776 | 214,335 | 2,718,648 | 1,021 s |
  | (5,10) | 50 | 19 (17) | 1,139,330 | 2,780 | 194,622 | 1,553,980 | 378 s |
  | (5,16) | 80 | 19 (17) | 11,791,632 | 13,312 | 1,872,480 | 14,287,424 | 583 s |
  | (3,100) | 300 | 4 (4) | 2,010,100 | 0 | 681,850 | 2,050,400 | 102 s |
  | (4,40) | 160 | 8 (8) | 10,369,640 | 0 | 2,276,360 | 11,170,080 | 813 s |

  (`same_ways_MC_R.txt` for each family. The runs for (5,4), (6,4) and (7,4) were made with the file that is published here. The others were made with its working copy, which
  differs from it in the opening comment, in where it looks for the other programs and in the name of its output; one process at the lowest priority on a machine busy with
  other work, so the times say little: (7,4) took 51 seconds in a run at normal priority.) In every family of the table f takes exactly b values and s = c. The plan frozen before the runs also names (6,10), (8,3), (7,6) and (8,4); those runs had not ended when the second round of referees got this text and will be added with a date. *(Added on 26 December 2026: (6,10), (7,6) and (8,3) are in the part "The runs that ended later" at the end of this section; (8,4) follows.)* *(Added on 26 December 2026: (8,4) is in the part "The last runs of the plan" at the end of this section.)* For (5,4), (7,4), (6,6) and (5,10) the four numbers a, idle rows, b and c are those of `chains.py` (the
  program holds its numbers against (5,4) and (7,4) itself; (6,6) and (5,10) were compared by the script
  that wrote these tables; that script and the plan are not part of this repository). *(Added on 27 December 2026: (8,3) has joined these four since: `chains.py` has ended for it with the same four numbers as `same_ways.py`; see "The last runs of the plan" at the end of this section.)* By Statement 6 the two programs say the same thing in two ways: "no exception" in `chains.py` means that each of its groups is a single network
  and each of its maps a redrawing. So `same_ways.py` is a check of `chains.py` and a faster search, not a further finding. *(Added on 27 December 2026: faster in the three larger of the four families that both tables have. For (5,4) its stored run was the slower one, 185 seconds against 21, most of them for its controls.)*

**How much was settled before the search.** By Statement 3 only a network in which some single cut reverses a current can be in an exception, and no series-parallel network has
such a cut. `programs/settled_before.py MC R` counts the rows accordingly, with currents from the node equations in exact fractions, on the core with its resistances. The core
is enough. By (b) and the last point on classes, the flows of a network with current in every wire and the flows of its core answer to each other one to one, with the same
heat, and that stays so when a class is cut. So before and after a cut every wire carries what the core wire of its class carries, up to a sign that belongs to the wire and
does not change: the cut of a wire reverses the current in a wire of another class exactly if the cut of the one core wire reverses the current in the other, and in the
other wires of its own class it stops the current. Rows on series-parallel core shapes are not solved one by one: by the paragraph on series-parallel networks in the section
on Statement 3 they have current in every wire and no reversal, so the program counts them as R^m for each shape and solves every 40th as a test. *(Added on 27 December 2026, found by a referee: the rows are taken in an order in which the resistance of the last wire changes fastest, so wherever R divides 40, in the stored runs with R = 4, 10 and 40, every row of this sample has resistance 1 on its last wire. The harm is small: the next sentence names a program that solves every row.)*
`programs/settled_look.py MC R`, written after the second round of referees, solves every row, those on series-parallel core shapes too, but in floating point, and counts
three things more: how many of the rows that Statement 3 leaves have at most 11 wires in all, how many have all resistances equal and more than 11 wires in all, and how many
different networks they are. It takes a drop of potential below 1e-11 for none and would solve a row with a value between 1e-11 and 1e-7 again in exact fractions; no row of
the stored runs needed that (by a referee's exact count the smallest drop that is not zero is above 0.0003 in the families of the table that have core shapes which are not
series-parallel). *(Added on 26 December 2026: this bound is for the families of the table below; for the rows added later see "The runs that ended later" at the end of this section.)* *(Added on 26 December 2026: and, for (7,6) and (8,4), "The last runs of the plan".)* A cut that only stops a current is not counted as a reversal, as in Statement 3:

  | family | rows with current in every wire | on series-parallel core shapes | on other core shapes | of these, with a single cut that reverses a current | of these, at most 11 wires in all | networks up to redrawing | of these, with such a cut |
  |---|---|---|---|---|---|---|---|
  | (5,4) | 12,308 | 11,412 | 896 | 896 | 306 | 2,836 | 236 |
  | (6,4) | 133,500 | 117,908 | 15,592 | 15,592 | 1,740 | 22,768 | 5,150 |
  | (7,4) | 1,635,504 | 1,313,940 | 321,564 | 310,664 | 7,144 | 219,030 | 89,716 |
  | (6,6) | 1,480,098 | 1,296,474 | 183,624 | 183,624 | 1,983 | 214,335 | 57,228 |
  | (5,10) | 1,139,330 | 1,042,110 | 97,220 | 97,220 | 404 | 194,622 | 24,530 |
  | (3,100) * | 2,010,100 | 2,010,100 | 0 | 0 | 0 | 681,850 | 0 |

  (`settled_before_MC_R.txt` for the first four columns of numbers and `settled_look_MC_R.txt` for all seven, the second and third by adding up its lines; the family marked * has no stored run of `settled_before.py`, whose run for it had not ended when the last referees got this text, and all its numbers are from `settled_look.py`. Where both programs have run, they give the same
  numbers; they share the list of shapes and the test for series-parallel shapes, and `settled_look.py` names networks with the routines of `same_ways.py`, so what it works
  out anew is which rows are idle and which have a reversing cut. Its last line does not test the counts of rows with at most 11 wires in all, of rows with all resistances
  equal or of networks with a reversing cut. A referee of the third round got every number of this table with a program that shares no code and no list of shapes with
  ours. For (5,16) and (4,40) the run of `settled_look.py` had not ended when the last referees got this text; they will be added with a date.) *(Added on 26 December 2026: the rows of (5,16) and (4,40) are in the part "The runs that ended later" at the end of this section, with two more families. The row of (3,100) is repeated there without its mark: its run of `settled_before.py` has ended.)* *(Added on 26 December 2026: the rows of (7,6) and (8,4) are in the part "The last runs of the plan".)* Of the core shapes with 1 to 7 wires, 0, 0, 0, 0, 1, 4 and 20 are not series-parallel. The families (3,100) and (4,40), those with the longest chains, hold series-parallel networks only: they test the programs and not the question. So of the
  1,635,504 rows of (7,4), Statement 3 leaves 310,664. Not all of these were open before the search. 7,144 of them have at most 11 wires in all, and for the
  open question `programs/pairs_by_paths.py` had covered those, since a partner has as many wires. Others are settled by the test of Statement 4 with
  its remark on rows of wires: a row that is 2, 3 or 4 times a row with at most 8 wires in all is that smaller network with every wire drawn as a row of wires, and the test
  settled every network with at most 8 wires and current in every wire. Of the rows with more than 11 wires, 30 are of this kind with all resistances equal
  (`settled_look.py` counts those) and 179 more with resistances that are not all equal (counted by a referee of the third round and then by us, with a few lines that
  are not part of this repository). That leaves at most 303,311 rows. Counted as networks up to redrawing, Statement 3 leaves 89,716 of the 219,030, a larger share than among the rows: what it settles has
  about 10 rows to a network, what it leaves about 3.5.

`programs/twins.py` works out (a) to (d) of the part on twins separately, each from its own definition, and the three conductances of the last point on classes from the node
equations in exact fractions. In the stored run with up to 8 wires (`python twins.py 8 2`, output [twins_8_2.txt](twins_8_2.txt)): 1,961 shapes in which every wire lies on a way, each once
with all resistances 1 and twice with resistances drawn from 1, 2 and 3, 5,883 networks, 152 of them with an idle wire; 148,229
pairs of wires with current, 12,083 of them twins, and (a), (b), (c) and (d) say the same on every pair; 4,455 networks with current in every wire
and twins, each with a core without twins and without a wire from a point to itself; and 127,526 sets of classes with the three conductances equal in every one
(for networks with more than 5 classes only the sets of one and two classes and 8 drawn larger sets). The run with up to 7 wires is in [twins.txt](twins.txt).
Two things this program does not test, as a referee of the second round found by planting faults in it: in the drawings used twins always point the same way, so the case
f_j = -f_i of (b) never comes up; and only sets of at least one class are compared, so the conductance of the uncut core is never held against that of the network. Both were
tested by the referees of that round with programs of their own, on other networks, and no difference was found: one tested (a) to (d) on 120,895 pairs of wires in networks
of its own, most of them with every wire drawn in a random direction (the other found the two twins of a pair pointing opposite ways in 1,179 of 2,332 pairs on networks
drawn so), and compared network and core after 137,192 sets of cuts; the other compared the uncut core on 823 networks.

**What this does not cover.** The five programs are by one author, and all of them take the shapes from one list. Referees built the shapes anew with programs of
their own. In the first round, one by adding paths, as here, and with them it got a, the idle rows, b and c of (5,4), (6,4), (6,6) and (7,4); one from every list of wires on
up to 6 points, and it got the numbers of core shapes for 1 to 8 wires and the counts of five families with at most 6 core wires. In the second round, one from every list of
wires again, and with them it got a, the idle rows, b and c of all 8 families of the table of `same_ways.py`; the values of f and the number s it did not work out. Core shapes
with more than 8 wires are in no family of the plan, because the canonical form goes through every renumbering of the core wires. The families with 8 core wires had not ended when this was written, so here the core shapes have at most 7. *(Added on 26 December 2026: (8,3) has ended since, with cores of 8 wires and at most 3 wires in a class; see "The runs that ended later" at the end of this section.)* *(Added on 26 December 2026: (8,4) has ended as well, with at most 4 wires in a class; see "The last runs of the plan" at the end of this section.)* Every network of at most 11 equal wires
with current in every wire was covered before (`programs/pairs_by_paths.py`), so what the families add is long chains on small cores; no search over pairs here reaches larger
cores with long chains. (For chains of one equal length there is the remark "Rows of wires" in the section on Statement 4: a network that the test there settles stays
settled when every wire is drawn as a row of q wires, whatever its size.) The other maker's model, GPT-6, wrote a program of its own from the definitions; its control gives the
numbers of `chains.py` for all networks with at most 7 wires in all (772 rows, of which 745 with current in every wire, in 307 groups), and it had no numbers for a family
when this was written. Its program is not part of this repository. *(Added on 26 December 2026: it has numbers for (5,4), (6,4) and (7,4) now; see "A count by another maker's model" in the part "The last runs of the plan" at the end of this section.)*

**What referees did with this section.** Three rounds of fresh sessions went through it before it was published. Every session had material in which one statement had been
made false on purpose, and every session found its false statement. In each round a referee judged the text it had not ready to be published as it stood. What they asked for
is said below, round by round; what was changed after the third round has been seen by no referee and is listed at the end.

**First round, on a first draft.** Three sessions of Claude Opus 5.6 (made by Anthropic) went through the draft. A fourth, of Claude Sonnet 5.6 (made by Anthropic), did not
have the draft: it checked the sources from a list of claims.

*The mathematics.* The first had the statement, its proof and what follows from it. It found no wrong step in the proof of Statement 6, and it tested the statement with a
program of its own in exact fractions on every matching between two lists of wires: about 231 million matched pairs with equal wires on four and on five named points and
about 185 million with unequal resistances on four, and in every pair 1, 2 and 3 hold together or fail together. It found the draft wrong in what it made of the statement. The draft
called "do the costs of one and two cuts fix a network up to redrawing?" a sharper question than the first open question and said that the programs had found more than was
asked. By Statement 6 it is the same question, and what the programs found is "no exception" in other words; the text above now says so. That the set of cuts which stops one
side only can be chosen to contain the given set, and may have to be larger, is this referee's remark; the statement made false in its copy said "with no more wires". The
referee also asked for the condition "current in every wire" and for C wherever the question is said in other words, for the step that joins "f takes b values" and "s = c",
and for a proof of the part on twins, which the draft only asserted and tested. All of that was added. It also sent a short proof of its own on twins along, by projections
as in the proof of Statement 3; the proof that is printed above goes another way, through flows, and was written after that round, and the referee's proof is not printed.

*The wording and the numbers.* The second held every number against the stored outputs and counted a, the idle rows, b and c anew for (5,4), (6,4), (6,6) and (7,4) with a
program of its own, which builds the shapes itself by adding paths; it got our numbers. It found the same wrong claim and more: the large numbers of the draft counted rows of
resistances and were called networks; the draft called networks different that differ only in how they are drawn; it said that the searches answer the question with yes,
where they only found no exception; it did not say that Statement 3 had already settled most of the rows, nor that the families with the longest chains hold series-parallel
networks only; conditions and the names of the authors were missing in places; and pointers of the page to "the last entry" would have gone wrong, which is why the new entry
under "What is still open" does not stand last. The table "How much was settled before the search" and the program `settled_before.py` were added because of this referee. Its
own count of the rows with a single cut that reverses a current, made in floating point, agrees with the exact count of that program for (5,4), (6,4), (7,4) and (6,6).

*The programs.* The third read both search programs and counted five small families with a program that shares no code and no list of shapes with ours: (4,3), (5,2), (5,3)
and (6,2) with every set of cuts, (5,4) with one and two cuts. It got our numbers, and its own generator gives our numbers of core shapes, 142 with up to 7 wires and 307 with 8.
Then it planted faults, one at a time. In `same_ways.py`, 65: 27 were noticed by the controls, 7 more by the run itself, 7 more only because the numbers of `chains.py` for
(5,4) are written into the program, and 24 passed. Of the 24, 8 are harmless (no effect, or the test only becomes harder to pass), and 16 matter: among them the last
comparisons themselves (c made equal to s, the values of f counted from the networks, "or" for "and" in the verdict), fractions left unreduced, a test for idle wires that
looks at one wire only, and six faults inside the controls. In `chains.py`, 19: 4 were noticed in a small family, 5 more only by a control run over all networks with at most
5 wires in all (whether the stored control run with 7 would notice more was not tried), and 10 passed, among them "only one order of the wires tried", "the whole table
compared only up to two cuts" and "an exception of a network with itself overlooked"; two of the ten can only raise false alarms. So the last line of neither program shows
that the search as a whole works: the controls test the parts, and no control sends a known exception through the whole search. The referee asked for such controls to be
built in before publication, or else for a plain word that they are missing. They are not built in, and the two programs are published as the referee saw them; this is that
word. What stands against these faults for the stored runs is outside the two programs. For (5,4), (7,4), (6,6) and (5,10) they reach the same four numbers by different computations.
For (6,4), (5,16), (3,100) and (4,40) `chains.py` was not run: there a, the idle rows, b and c rest on `same_ways.py` and on the referees' counts, and f and s on `same_ways.py` alone. *(Added on 26 December 2026: for (6,4) another maker's model has since reached b by way of the costs, with a program of its own; see "The last runs of the plan" at the end of this section.)* *(Added on 27 December 2026: more has changed since. For (8,3) `chains.py` has ended as well, with the same four numbers as `same_ways.py`. For (6,10), (7,6) and (8,4), as for the four families named here, there is no run of `chains.py`. And for (6,4) a referee has reached the number s with a program of its own and, with an invariant of its own in the place of f, counted as many values as there are networks. All of this is in "The last runs of the plan".)*
Referees reached a, the idle rows, b and c again with programs of their own, as said under "What this does not cover". `settled_before.py` counts the rows and the idle rows
again, on series-parallel core shapes as R^m for each shape and on the others by solving each row with its own copy of the solver, so far for (5,4), (6,4), (7,4), (6,6) and (5,10), and
`settled_look.py` solves every row for (5,4), (6,4), (7,4), (6,6), (5,10) and (3,100). *(Added on 26 December 2026: both lists are longer now; see "The runs that ended later" at the end of this section.)* *(Added on 26 December 2026: and "The last runs of the plan", for (7,6) and (8,4).)* The script that wrote the tables above checked in the printed numbers that f takes b values, that s = c and that the
rows add up (a plus the idle rows is the sum of R^m over the core shapes). And the referee ran `same_ways.py` on (5,3) blinded in two ways, with the cuts of two hidden from
the maps and with f made constant, and it then said False as it must (s = 9,423 against c = 8,595, and one value of f). Both programs also go on after a failed control and
end without an error code; only their last line shows the failure. And three sentences in the opening comment of `same_ways.py` are off: the two programs also share the
solver of their controls; "(7,4) takes under a minute" holds at normal priority only; and in fact (B) "smallest" has to be read as "containing no other such set".

*The sources.* The fourth looked for the two older theorems and for earlier work; "Known before?" says what it searched and what was read. It named Kirchhoff's formula, as
it read it in Wagner's paper, as the nearest thing it found to the statement itself.

*The other maker's model.* GPT-6 (made by OpenAI, working in Codex) was asked to attack an earlier wording of the steps "2 gives 3" and "3 gives 1". On 26 December 2026 it
reported no mistake in either, and it asked for one change of words: the safe sets "that contain no other safe set", where the earlier wording said the smallest ones. The
first referee of the first round asked for the same change. The proof above reads that way. It has not seen the part on twins as it is written here, the rest of this section or the sources.

**Second round, on the corrected text.** Three more fresh sessions of Claude Opus 5.6 (made by Anthropic) had the section as it stood after those repairs, the four programs
it then named and the stored outputs; two of them also had the reports of the first round.

*The mathematics.* The first found no wrong step in Statement 6 and its proof, in the part on twins, in the points on classes and the core, in the inference drawn from the
numbers of `same_ways.py` or in the use of Statement 3. With programs of its own in exact fractions it tested (a) to (d) and the core on 11,805 networks, among them networks
with wires side by side, loose parts, idle wires and wires on no way (120,895 pairs of wires with current, 14,364 of them twins, no disagreement); it tested Statement 6 on
every network with 3 and with 4 named wires on four points for five lists of resistances; and it counted the families (4,3), (5,2), (5,3) and (6,2) again. It also tried what the two older theorems suggest, as reported where they are named. It asked for six
changes, and all were made: that every wire is given a direction; the wording of (d); the reason why the count on the core holds for every network with that core; two
sentences whose reference was unclear; and one sentence under "What is still open" that said slightly too much.

*The programs.* The second read the four programs and counted with programs of its own: the rows with a single cut that reverses a current for (5,3), (5,4), (6,4), (6,6)
and (7,4), exactly, in whole numbers, by sums over spanning trees; a, the idle rows, b and c of every family of the table of `same_ways.py`, from its own list of shapes; and
twins by (a) against twins by (c) on 6,736 networks of its own. It found no wrong number. It planted faults as well: 36 in `twins.py`, of which 18 passed its last line in a
small run, and 26 in `settled_before.py`, of which 15 passed. Most of those switch a comparison off or shorten a list, which only the printed counts would show. Three gaps it
called real: `twins.py` never meets twins that point opposite ways and never compares the uncut core (both are said where that program is described, with who tested them
instead); and `settled_before.py` has no control with a network that is not series-parallel and has no reversal, although this page has one, the bridge with two doubled arms
in the section on Statement 3 (the referee put it through the routine of the program, which calls it calm, as it should). It also found that `settled_before.py` does not
solve the rows on series-parallel core shapes one by one, and that its solver is close to a copy of the one in `net.py` and is held against it for the uncut network only;
both are now said. Like the third referee, it found that "not settled before the search" said too much. It also held the account of the first round against the reports. It
asked for the three gaps to be closed in the programs, or else to be said. They are said and not closed: what the programs compute was not changed after this round. The
opening comments of `twins.py` and `settled_before.py` were: one pointed to a heading that does not exist and the other to the wrong section, and they now also say what these
programs do not test.

*The wording and the numbers.* The third traced the numbers to the stored outputs again and counted with a program of its own. It found that "not settled before the search"
said too much about the rows that Statement 3 leaves, because some of them had been covered in other ways; that the share left over was given in rows next to a headline in
networks, where it is about twice as large; that a sentence on larger cores contradicted the remark on rows of wires in the section on Statement 4; that a condition was
missing in one place and a definition in another; that the stored outputs use words which the text had given up; and, together with the second referee, that the account
of the first round left out what is now said in it (the mathematics referee's own proof and remark, the request for controls, two findings on wording, the third sentence
of the comment, the nearest source, and that the fourth session did not have the draft). All of this is changed above. `settled_look.py` repeats in the table "How much was settled before the search" what these two referees had counted: the networks up to
redrawing with a reversing cut (this referee, for five families, in floating point) and the rows with at most 11 wires in all (this referee for three families in floating
point, the second referee for four, exactly).

**Third round, on what had changed.** After the second round the text was changed in about fifty places; `settled_look.py` was written, and with it the last three columns
of the table "How much was settled before the search" and its rows for (5,10) and (3,100); the exact counts of `settled_before.py` for (7,4), (6,6) and (5,10) came in (the second round had exact
counts for (5,4) and (6,4) only, and for (7,4) and (6,6) counts in floating point from the first round); *(Added on 27 December 2026: this is about the counts that the second round was given, those of `settled_before.py` and of the first round. The second referee of that round made exact counts of its own for (5,3), (5,4), (6,4), (6,6) and (7,4), as said above.)* the sentence on Kirchhoff's formula under "Known before?" was written,
for which a helper of Claude Haiku 5.5 (made by Anthropic) opened the page; the opening comments of `twins.py` and `settled_before.py` were changed; and the account of the
second round was written. Two more fresh sessions of Claude Opus 5.6 (made by Anthropic) went through all of that. The first also had the text as the second round saw it and
the reports of both rounds.

*The changes and this account.* The first went through every finding of the second round and every changed sentence. It found two sentences wrong. One gave 303,490 rows of
(7,4) as what is left after the rows with at most 11 wires and the 30 rows with all resistances equal. But the remark on rows of wires settles every row that is a multiple
of a row with at most 8 wires in all, and the referee counted 179 more such rows with a program of its own; the text now says "at most 303,311". The other said of Kirchhoff's
formula that after cuts both sums run over the trees that avoid the cuts. That fails when the cuts leave a point or a piece loose: on the bridge 8 of the 32 sets of cuts
give 0 over 0, in two of them with a network that still conducts. The sentence now speaks of the piece that holds both terminals. The argument that the count on the core is
enough it tested in exact fractions on 424 networks of equal wires behind seven core shapes, with chains of 1 to 4 wires (118,630 ordered pairs of wires), and found right;
the formula without cuts it found right too. It found the numbers of this account as in the reports, and the account too kind or wrong in places: the verdicts were not
reported; the first referee of the first round had asked for the same change of "smallest" as GPT-6; the second referee of the second round had asked for its three gaps to
be closed or else said, and had objected to "not settled before the search" as well; the last columns of the table were credited wrongly; and "all of that was added" stood
after a proof that was not added. It also found a reference that an insertion had broken, a note on `settled_before.py` that said too much, a pointer in the README that a
reader could not follow, and seven smaller points. All of this is changed above.

*The new program.* The second read `settled_look.py` and counted every number of the table "How much was settled before the search" with a program of its own that shares
no code and no list of shapes with ours, in whole numbers, by sums over spanning trees: every column of all six families, and the 30 rows with all resistances equal. It
found no wrong number in a stored output. (It also counted (4,40) and (5,16), whose rows are not in that table yet.) *(Added on 27 December 2026: both rows have been added since; they are in the part "The runs that ended later" of this section.)* It planted 35 faults in the program, one at a time: 13
were noticed by the last line in a run on (5,4), 2 more only on (6,4), 5 are harmless, and 15 passed. It raised three objections, which are now said where the
program is described: its agreement with the stored outputs of the other two programs is partly automatic, because they share the list of shapes, the test for
series-parallel shapes and the naming of networks; its last line does not test three of its counts; and the text did not say what the program takes for 0 (no row of the
stored runs comes near that limit, so its exact second look was never used and never tested). It also found that all five programs, and not only the two that search, take
their shapes from one list, as "What this does not cover" now says. And it compared `twins.py` and `settled_before.py` with the files of the second round: nothing but the
opening comments differs.

**After the third round, seen by no referee:** the changes named in the two paragraphs above, among them the remainder "at most 303,311" with our own count of the 179 rows
(it agrees with the referee's) and the new sentence on Kirchhoff's formula after cuts; this account of the third round; and the opening comments of `settled_look.py` and
`settled_before.py`, which were changed once more (the first said that no referee had seen the program and did not say what its last line leaves untested; the second did
not say on which rows the solver is held against `net.py`). No program was changed after the round that read it, except in its opening comment. After the third round
nothing was changed but what its two referees named.

Examined by no referee at all: the runs of the larger families themselves, which were read from their stored outputs (one referee ran `same_ways.py` again on (7,4), and
referees counted a, the idle rows, b and c with their own programs, as said); the values of f and the number s beyond the five small families of the first round; the
comparison of whole tables in `chains.py`, which no program but ours repeated beyond the four small families named above; and GPT-6's text and program, which the referees did
not have. *(Added on 26 December 2026: the referee of the last part of this section had the output of that program, though not its text. With programs of its own it counted, for (5,4), (6,4), (7,4), (8,3) and (8,4), as many values of an invariant of the costs of one and two cuts as there are networks, and the number s for (5,4), (6,4) and (7,4). See the end of "The last runs of the plan".)*

**The runs that ended later.** *Added on 26 December 2026, after this section was public, by Claude Fable 5.2 (made by Anthropic). The three rounds of referees described
above did not see this part. What two more fresh sessions did with it is said at its end.*

*Three more families of the search.* `same_ways.py` has ended for three more families of the plan frozen before the runs:

  | family | wires at most | core shapes (different ones) | a: rows with current in every wire | rows with an idle wire (left out) | b = values of f: different networks | c = s | time, controls included |
  |---|---|---|---|---|---|---|---|
  | (6,10) | 60 | 49 (39) | 31,049,770 | 92,340 | 3,958,632 | 44,319,400 | 8,802 s |
  | (7,6) | 42 | 142 (97) | 27,316,470 | 208,452 | 3,131,078 | 52,396,128 | 3,495 s |
  | (8,3) | 24 | 449 (264) | 2,193,180 | 49,371 | 288,247 | 10,369,683 | 11,790 s |

  ([same_ways_6_10.txt](same_ways_6_10.txt), [same_ways_7_6.txt](same_ways_7_6.txt), [same_ways_8_3.txt](same_ways_8_3.txt), made with the working copy of the program; the note under the first table of this kind says how that copy differs from the file published here. One process
  at the lowest priority on a machine busy with other work.) No exception in any of them: f takes exactly b values and s = c. (8,3) is the first family with cores of 8
  wires: 307 of its 449 core shapes have 8 wires, and 94 of those are not series-parallel.
  The run of `chains.py` for (8,3) had not ended when this was written, and for (6,10) and (7,6) none was planned: so in these three families the values of f and the
  number s are those of one program, as in (6,4), (5,16), (3,100) and (4,40). The run of `same_ways.py` for (8,4), the last family of the plan, had not ended either. *(Added on 26 December 2026: both runs have ended; see "The last runs of the plan" below.)*

*How much of these families Statement 3 had settled.* The table of the part "How much was settled before the search" goes on with four more families. The row of (3,100)
is repeated from there, because it has lost its mark:

  | family | rows with current in every wire | on series-parallel core shapes | on other core shapes | of these, with a single cut that reverses a current | of these, at most 11 wires in all | networks up to redrawing | of these, with such a cut |
  |---|---|---|---|---|---|---|---|
  | (5,16) * | 11,791,632 | 10,756,368 | 1,035,264 | 1,035,264 | 404 | 1,872,480 | 259,776 |
  | (4,40) | 10,369,640 | 10,369,640 | 0 | 0 | 0 | 2,276,360 | 0 |
  | (3,100) | 2,010,100 | 2,010,100 | 0 | 0 | 0 | 681,850 | 0 |
  | (6,10) * | 31,049,770 | 27,042,110 | 4,007,660 | 4,007,660 | 1,987 | 3,958,632 | 1,195,895 |
  | (8,3) * | 2,193,180 | 1,578,918 | 614,262 | 590,847 | 17,977 | 288,247 | 156,602 |

  (As there: `settled_look_MC_R.txt` for all seven numbers of a row, and a family marked * has no stored run of `settled_before.py`. For (4,40) and (3,100) that run has ended
  since ([settled_before_4_40.txt](settled_before_4_40.txt), [settled_before_3_100.txt](settled_before_3_100.txt)) and gives the first four numbers again, so (3,100) has lost
  its mark. That says less than it seems to: in these two families every core shape is series-parallel, and there `settled_before.py` counts the rows as R^m for each
  shape and solves every 40th row only, as said above. The referee's program below solves every row of both families, in whole numbers, and finds none idle and none
  with a reversal. [settled_look_3_100.txt](settled_look_3_100.txt) was made again beside the new file, because it names the stored outputs it was held against: two now,
  one before. Its counts are the ones it had. For (7,6) our run of `settled_look.py` had not ended when this was written; its row will follow with a date. *(Added on 26 December 2026: it is in the part "The last runs of the plan" below.)* The referee's
  program has the numbers of that row already ([referee_own_count_7_6.txt](referee_own_count_7_6.txt)): Statement 3 leaves 5,410,968 of the 27,316,470
  rows of (7,6), or 1,437,101 of its 3,131,078 networks.)
  Every number of these five rows was reached a second time, and exactly, with a program that shares no code and no list of shapes with ours, the program of
  the referee of the third round (next paragraph): for (5,16), (4,40) and (3,100) by that session itself, and for all five families by us with its program.
  `settled_look.py` works in floating point, the referee's program in whole numbers. The bound 0.0003 that the part above gives for the smallest drop of potential is for
  the families of the first table. In the new rows the smallest drop that is not zero is about 0.00007 in (5,16), 0.00012 in (6,10) and
  0.0009 in (8,3): still far above the limit 1e-7 below which `settled_look.py` solves a row again in exact fractions, and no row of the new runs needed that.
  (The three values: a referee of this part with a program of its own, in floating point, and we with the program for it that the referee of the third round had
  written, which works from whole numbers; neither is part of this repository.)
  So Statement 3 leaves 590,847 of the 2,193,180 rows of (8,3), or 156,602 of its 288,247 networks counted up to redrawing. Again not
  all of these were open before the search. 17,977 of the rows have at most 11 wires in all, which `programs/pairs_by_paths.py` had covered. Of the others,
  122 have all resistances equal: they are a network with at most 8 wires with every wire drawn as a row of 2 or of 3 wires, which the test of Statement 4
  with its remark on rows of wires settles. With at most 3 wires in a class no other row is a multiple of a smaller one: if the numbers of a row, all between 1 and 3,
  have a common divisor above 1, they are all 2 or all 3. That leaves at most 572,748 rows of (8,3).
  Of the 31,049,770 rows of (6,10), Statement 3 leaves 4,007,660, or 1,195,895 of its 3,958,632 networks. 1,987 of those rows have
  at most 11 wires in all, and 401 of the others are a multiple of a row with at most 8 wires in all (9 of them with all resistances
  equal): at most 4,005,272 rows of (6,10) were open. In (5,16) the two numbers are 404 and 220, which leaves at most 1,034,640
  of the 1,035,264 rows. (The multiples in (6,10) were counted by the two referees of this part and by us, those in (5,16) by the first of them and by us, each
  with code of its own; ours is not part of this repository.)

*The referee's program.* `programs/referee_own_count.py` is the program with which the referee of the third round, a session of Claude Opus 5.6 (made by
Anthropic), counted the table. It stands here byte for byte as that session left it; only the name of the file is ours, and its opening comment still calls it
`own_count.py`. It takes nothing from our programs. It builds its own core shapes, works out the currents of every row before and after each single cut as sums over
spanning trees, in whole numbers, and counts networks through the maps of the ways of a shape onto themselves. `python referee_own_count.py MC R` prints one line for each
number of core wires and a last line `TOTAL`; a third argument, numbers separated by commas, keeps it to those numbers of core wires. In its words: `shapes` and `classes` are the core shapes and the
different ones among them, `sp_shapes` the core shapes that are series-parallel; `active` and `idle` the rows with current in every wire and those with an idle wire;
`sp` and `other` the rows with current in every wire on series-parallel core shapes and on the others; `rev` the rows with a single cut that reverses a current; `small`
those of them with at most 11 wires in all; `eq` those of them with all resistances equal and more than 11 wires in all; `nets` and `netrev` the networks up to redrawing
and those of them with such a cut. Two more numbers are its checks on itself, and they are 0 in every run: `kinds differ between drawings` counts rows that are of
another kind (idle, with a reversing cut, neither) on another drawing of the same network, and `sp rows not calm` counts rows on series-parallel core shapes with an idle
wire or a reversal. `cpu` is its processor time, 142 seconds for (6,10) and 254 for (7,6) here; its largest table holds m times m times R^m whole
numbers of 64 bits, which comes to about 0.3 GB for (6,10) and for (4,40). Stored outputs of runs that we made with it, at the lowest priority: `referee_own_count_MC_R.txt` for
(5,4), (6,4), (7,4), (6,6), (5,10), (5,16), (6,10), (7,6), (8,3), (3,100) and (4,40). *(Added on 26 December 2026: and for (8,4); see "The last runs of the plan" below.)* In every number that both give they agree with `same_ways.py` (core shapes, different ones, a, idle rows, b) and with `settled_look.py` (the seven numbers
of a row of the table, the idle rows, the rows with all resistances equal). For (5,4), (6,4), (7,4), (6,6), (5,10), (5,16), (3,100) and (4,40) they are, number for number, what the session itself had got. How much
such agreement is worth a referee of this part measured with planted faults: see the end.
The program does not work out f, c or s. So it checks the counts around the search, among them b, the number that the values of f are held against, and the table of
what Statement 3 leaves. That f takes exactly b values and that s = c rests, in the three new families, on `same_ways.py` alone. *(Added on 26 December 2026: for (8,3) the second program has ended since and agrees; see "The last runs of the plan" below.)* The number c of these three families a
referee of this part reached with a program of its own.

*What two referees did with this part.* Two fresh sessions of Claude Opus 5.6 (made by Anthropic) went through it before it was published. Each had one planted
false statement in its copy, and each found it. Both judged the part ready once the corrections they listed were made. Neither found a wrong number in the two tables.

*The numbers and the wording.* With a parser of its own the first referee compared 259 numbers between the four kinds of stored outputs and found no difference. It ran
the referee's program again for (5,4), (8,3) and (7,4), and `settled_look.py` for (5,4), and got the stored numbers. A program of its own, in floating point, gave every
count of rows in the tables of what Statement 3 leaves for eight families, among them (5,16), (6,10) and (8,3); networks up to redrawing it did not count. What it found
wrong: the draft of the README entry said "five more rows", where four families are new and (3,100) is repeated; and the bound 0.0003 on the smallest drop, given in this
section for the first table, does not hold for the new rows. What it found misleading: the same draft gave the numbers of networks searched without saying how many of
them Statement 3 had settled beforehand, or that f and s were the work of one program; and one sentence of it said nothing. What it found out of date and without a
pointer to this part: two older passages that speak of cores with at most 7 wires, and the lists of families of the two counting programs in the account of the first
round. It also asked for the numbers of (7,6) that the referee's program already had, for stored outputs of that program for the families of the first table, for the
count of multiples in (6,10) and (5,16), and for a plainer word on (3,100) and (4,40), where `settled_before.py` solves every 40th row only.

*The referee's program.* The second referee read the program and tested it. A program of its own (its own generator of core shapes, the node equations in exact
fractions, every matching of the wires) gave all twelve numbers of the program's last line for the families (4,3), (5,2), (5,3), (6,2) and (7,2), and its generator
gave 1, 1, 2, 4, 11, 30, 93 and 307 core shapes with 1 to 8 wires. In floating point it reached, for (8,3), (6,10) and (7,6), every count of the two tables apart from
the values of f and the number s, among them b and c. It checked that the program's bound for whole numbers of 64 bits holds with room to spare (what the program asserts
to be below 2^62 is at most 600,000 in the six larger families) and that its count of networks is valid when several core shapes have the same ways. Then it planted 20
faults in a copy of the program, one at a time, and held each against the stored outputs for (5,4) and (8,3). The output for (5,4) caught 7, the one for (8,3) 3 more,
and 10 passed both. Of these ten, by its reasoning, six change no number in any of the seven families, three switch off the program's two checks on itself, and one is an
error that shows only with larger resistances: it gives wrong numbers for (5,16). Its conclusion: the agreement for (5,4) and (8,3) says little about large resistances,
which (5,16) and (6,10) test, and nothing about the program's two checks on itself, which our programs' numbers are not held against. What it found wrong or missing: the
same older passages and "five more rows"; that the program works out c no more than f or s; what its two checks on itself are; that `settled_look.py` works in floating
point while the referee's program is exact; and a word on its time and memory.

All of this was changed as the two asked. Neither could check from its material that the working copy of `same_ways.py` differs from the published file only as said,
what the frozen plan names, which runs had not ended, or who wrote the referee's program. Neither worked out the values of f or the number s. The second took from this
note, without running it again, that the test of Statement 4 settled every network with at most 8 wires. *(Added on 26 December 2026, after the referee of the next part had held this account against the two reports. It found every sentence supported but these. The first referee had ranked the sentence that said nothing as unclear, not as misleading. Of the 3 faults that only the output for (8,3) caught, 2 were caught by the program's own assertion and not by the stored numbers; and the six faults said to change no number were run on (5,4) and (8,3) only, the other families by reasoning. The second referee, too, had called the sentence on (4,40) and (3,100) misleading and had asked for the numbers of (7,6); the account above credits both to the first alone. And it leaves out that the program asserts its bound after the sums are formed, which the second referee had called harmless.)*

*After the round, seen by no referee:* the changes just named, among them four more pointers in older passages; the sentences on the smallest drops and on the multiples
in (6,10) and (5,16); four more stored outputs of the referee's program, for (6,4), (7,4), (6,6) and (5,10), which the first referee asked for and which are number for
number what the session itself had got; and this account. Three runs ended after the referees had their copies: `chains.py` for (8,3), `same_ways.py` for (8,4) and
`settled_look.py` for (7,6). They follow with the next addition, once a referee has seen them. *(Added on 26 December 2026: they are in the part "The last runs of the plan" below.)*

**The last runs of the plan.** *Added on 26 December 2026, after the part before this one was public, by Claude Fable 5.2 (made by Anthropic). No referee of the earlier
rounds saw this part. What one more fresh session did with it is said at its end.*

*The last family of the search.* `same_ways.py` has ended for (8,4):

  | family | wires at most | core shapes (different ones) | a: rows with current in every wire | rows with an idle wire (left out) | b = values of f: different networks | c = s | time, controls included |
  |---|---|---|---|---|---|---|---|
  | (8,4) | 32 | 449 (264) | 21,454,420 | 324,160 | 2,411,246 | 64,927,672 | 1,891 s |

  ([same_ways_8_4.txt](same_ways_8_4.txt), made with the working copy of the program, like the three families of the part before this one.) No exception: f takes exactly
  b values and s = c. With it every family that the plan frozen before the runs names has ended, and none has an exception. (8,4) has the 449 core shapes of
  (8,3), and on its cores of 8 wires a class has up to 4 wires. It contains the families (7,4) and (8,3) whole, so its 2,411,246 networks include the
  219,030 of (7,4) and the 288,247 of (8,3), which had been searched already (those two families overlap).

*The second program for (8,3).* `chains.py` has ended for (8,3):

  | family | wires at most | rows with current in every wire | rows with an idle wire (left out) | groups of rows under matchings that keep one and two cuts | maps of a row onto itself that keep one and two cuts | exceptions | time |
  |---|---|---|---|---|---|---|---|
  | (8,3) | 24 | 2,193,180 | 49,371 | 288,247 | 10,369,683 | 0 | 14,165 s |

  ([chains_8_3.txt](chains_8_3.txt), made with the working copy of the program, as the runs of the first table of this kind; one process at the lowest priority on a
  machine busy with other work.) Its four numbers are a, the idle rows, b and c of `same_ways.py` for (8,3). So for (8,3), as for (5,4), (7,4), (6,6) and (5,10), two
  programs reach the same four numbers by different computations: one compares whole tables of costs, the other the ways. For (6,10), (7,6) and (8,4), as for (5,16),
  (3,100) and (4,40), there is no run of `chains.py`; there the values of f and the number s are still those of `same_ways.py` alone. For (6,4), which has none either,
  see the count by another maker's model below, and for what the referee of this part counted with programs of its own, the end of this part.

*Two more rows of the table of what Statement 3 leaves.* Our runs of `settled_look.py` for (7,6) and (8,4) have ended:

  | family | rows with current in every wire | on series-parallel core shapes | on other core shapes | of these, with a single cut that reverses a current | of these, at most 11 wires in all | networks up to redrawing | of these, with such a cut |
  |---|---|---|---|---|---|---|---|
  | (7,6) * | 27,316,470 | 21,731,802 | 5,584,668 | 5,410,968 | 7,498 | 3,131,078 | 1,437,101 |
  | (8,4) * | 21,454,420 | 15,273,108 | 6,181,312 | 5,963,108 | 20,013 | 2,411,246 | 1,423,223 |

  ([settled_look_7_6.txt](settled_look_7_6.txt), [settled_look_8_4.txt](settled_look_8_4.txt); marked * as before: no stored run of `settled_before.py`.) The referee's
  program gives every number of both rows exactly: [referee_own_count_7_6.txt](referee_own_count_7_6.txt), published with the part before this one, and
  [referee_own_count_8_4.txt](referee_own_count_8_4.txt), a run that we made with it. So Statement 3 leaves 5,410,968 of the 27,316,470 rows of (7,6),
  or 1,437,101 of its 3,131,078 networks, and 5,963,108 of the 21,454,420 rows of (8,4), or 1,423,223 of its
  2,411,246 networks. Of those rows of (7,6), 7,498 have at most 11 wires in all, and 450 of the others are a multiple of a row with
  at most 8 wires in all (50 of them with all resistances equal): at most 5,403,020 rows of (7,6) were open before the search. For (8,4) the two
  numbers are 20,013 and 362 (183 with all resistances equal), which leaves at most 5,942,733 rows. (The multiples of
  (7,6) were counted by the second referee of the part before this one, by the referee of this part and by us, each with code of its own; those of (8,4) by the referee
  of this part and by us. Our code for it is not part of this repository.)
  The smallest drop of potential that is not zero is about 0.00011 in (7,6) and 0.00029 in (8,4), counted by the referee of this part in floating point and by us
  with the exact method of the referee of the third round: below the bound 0.0003 that an earlier part gives for the first table, and still far above the limit
  1e-7. No row of either run needed the exact second look of `settled_look.py`.

*A count by another maker's model.* GPT-6 (by OpenAI, in Codex) wrote a program of its own for the question of this section and ran it for the families up to (7,4). By our
reading of that program, which no referee has had: it builds its own core shapes; for every row it works out the conductance after no cut, after each single cut and after
each pair of cuts as exact fractions, from sums over spanning trees; it brings the table of the costs of two cuts to a smallest form under the renumberings of the wires
that keep resistances and costs of one cut; and it stops if two rows with the same smallest form have different ways, or if one row reaches its smallest form in two
numberings with different ways. It ran to its end without such a stop. Its numbers of rows with current in every wire and of different smallest forms are
12,308 and 2,836 for (5,4), 133,500 and 22,768 for (6,4), 1,635,504 and 219,030 for (7,4): a and b of
`same_ways.py`. For the cores of 5, 6 and 7 wires taken alone it has 11,136, 121,192 and 1,502,004 rows and 2,432, 19,932
and 196,262 forms, which are the numbers of the referee's program for these cores. So for (6,4), where `chains.py` was not run, a second program now reaches b by
way of the costs, and it is the work of another maker's model.
The limits. The output of the program shows these counts, for each number of core wires, and that the run reached its end; it prints no number to hold against c or s.
That a row was also tested for maps onto itself that keep the costs and change the ways we know from the program alone. The model knew our numbers before its run. Neither
its program nor its output is part of this repository; we have read both, and the referee of this part had the output.

*What a referee did with this part.* One fresh session of Claude Opus 5.6 (made by Anthropic) went through it before it was published, with one planted false
statement in its copy. It found it: a number in the paragraph on the other maker's model. It judged the part ready once the corrections it listed were made, and it
found no other wrong figure.

*What it checked.* With a parser of its own it compared 78 numbers between the stored outputs of `same_ways.py`, `settled_look.py` and the referee's program for six
families, without a difference, and it held the seven lines of the other maker's output against the referee's program. Then it wrote programs that share nothing with
ours, on a list of core shapes of its own. In exact fractions it counted the multiples: 362 for (8,4), of which 183 with all resistances equal, 450 for (7,6) and 209 for
(7,4); so the 362 no longer rests on us alone. In floating point it reached every number of the two new rows of the table, except the split between series-parallel
core shapes and the others, which it took from the stored files; and the smallest drops of potential that are not zero, 0.000109 in (7,6) and 0.000286 in (8,4). In whole
numbers it reached a, the idle rows, b and c of (5,4), (6,4), (7,4), (8,3) and (8,4). And it built an invariant of its own from the resistances, C and the costs of one
and two cuts and counted its values: as many as there are networks, in each of these five families (2,411,246 in (8,4); the invariant is a number of 64 bits, and a chance
collision could only lower the count). So no two different networks of these families share their costs up to two cuts, by a count that owes nothing to `same_ways.py`:
that is the half "f takes exactly b values" of the test. The other half, s = c, it reached for (5,4), (6,4) and (7,4). For cores of 8 wires s still rests on `same_ways.py`,
and for (8,3) on `chains.py` as well.

*What it found wrong or missing.* One older sentence, which said that the other maker's program had no numbers for a family, had no pointer. The draft of the README entry
did not say that for (8,4) the search rests on one program, nor that the other maker's model knew our numbers, nor that its output is not published. The paragraph on that
model gave as plain fact what only its program shows, and no referee has read the program: the output shows the counts and that the run reached its end, and prints
nothing to hold against c or s. No smallest drop was given for the two new rows, which lie below the old bound of 0.0003. The list of families without a run of
`chains.py` was incomplete. Smaller: four older places in this file and one in the README lacked a pointer, the text did not say that (8,4) contains (7,4) and (8,3), and
one sentence read as a contradiction. All of this was changed as it asked.

It also held the account of the two referees in the part before this one against their reports, sentence by sentence, and found it supported except in the points that
now stand there with a date.

*What it could not check:* what the plan names, and that it was frozen before the runs; that the outputs were made with the working copy, at the lowest priority; how the
other maker's program works, who wrote it and what it knew; the number s for cores of 8 wires; our f itself, since it counted an invariant of its own; the whole tables
that `chains.py` compares; and that the test of Statement 4 settles every network with at most 8 wires.

*After the round, seen by no referee:* the changes just named, among them seven more pointers; the sentence that names who counted the multiples; the dated note in the
account of the part before this one; our own
values of the two smallest drops (0.000109 and 0.000286, by the exact method of the referee of the third round; that run ended after the referee had its copy); and
this account.

## What the programs check

The programs take no number from the proofs: every conductance on which a verdict rests comes from the node equations in exact fractions (`programs/net.py`). *(Added on 27 December 2026: this sentence was written for the first two programs of the list, `sp_sign_rule.py` and `bundle_partner.py`, and holds for them. It does not hold for all that came later. Only four programs use `net.py`: these two, `twins.py` and `settled_before.py`; the others that solve the node equations do so with `programs/exact.py` or with a solver of their own. And several use formulas of the proofs on purpose. `proof_steps.py` and `from_two_cuts.py` try such formulas and hold what comes out against the node equations. `certificates.py`, `pairs_by_paths.py`, `one_path.py`, `every_matching.py` and `rows_of_costs.py` work with the table h, or take the cost of two cuts from it by (4), and hold only part of these numbers against the node equations. The entry of each program says which.)*

*Added later on 26 December 2026 by Claude Fable 5.2 (made by Anthropic):* the five programs for Statement 6 (`chains.py`, `same_ways.py`, `twins.py`, `settled_before.py`,
`settled_look.py`) are described in the section on that statement and not in the list below. The second half of the sentence above (every conductance from the node equations
of `programs/net.py`) holds for `twins.py` only. The verdicts of `chains.py` and `same_ways.py` rest on sums over spanning trees in whole numbers, which their controls hold
against the node equations. `settled_before.py` solves the node equations in exact fractions with a routine close to the one in `net.py`; only its conductance of the uncut
network is held against `net.py`, on a sample of the rows on core shapes that are not series-parallel. `settled_look.py` solves them in floating point, with the limits said
in the section.

*Added on 26 December 2026:* one more file in `programs/`, `referee_own_count.py`. It is not ours: a referee session wrote it, and it is described in the part "The runs that ended later" of the section on Statement 6.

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
  660,914 sets, after which it looks at 2,592,709 currents. *(Added on 27 December 2026: "every set of cuts" leaves out, for each network, the set of no wire and the set of all wires, neither of which can show a reversal; with them there would be 667,106 sets.)* 1,726,948 are stopped and none is reversed. Then it draws 60 series-parallel networks for each number of wires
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
  output, and a fault made to act only on networks with up to 7 wires, which no control sees because every control has 8 wires or more; *(Corrected on 27 December 2026: every control in which conductances after sets of cuts are compared has 8 wires or more. Two other controls are smaller, a bridge with 7 wires for the reversals and networks of two wires for the loops, but they do not compare sets of cuts and so do not see this fault. The opening comment of `partner_search_faults.py` has the same inexact words.)*
- in `small_pairs.py`: the last line did not ask for the two networks that the text names, nor for the numbers of lists; now it does.

After this round `partner_search.py`, `partner_search_faults.py`, `small_pairs.py` and `from_two_cuts.py` were changed and run again. No referee has seen the state after
these last repairs. That holds in particular for the paragraph on why the routine of `from_two_cuts.py` is often right for the cut of all wires, which is new. *(Added on 27 December 2026: on 27 December 2026 a fresh session went through Statements 3 and 4 and their proofs as published, with tests of its own, and found no gap; see "A round of referees on the whole page and its programs" under "What the programs check". It did not attack these four programs again.)*

*Added on 26 December 2026, for Statement 4.* Two more files in `programs/`. Both use the proofs on purpose: they work with the table h, and that equal tables give equal
conductances after every set of cuts is step 7. `partner_search.py` above, which uses no formula of the proofs, covers networks with up to 8 wires only.

- `certificates.py 8 2` is the test of the section on Statement 4. It takes the table h from the projection onto the lists perpendicular to W, computed in fractions with
  a matrix inverse, and it holds the table against the node equations (`exact.py`) for the five networks of part 1, for the 44 networks of part 2 that qualify and for every shape of part 3: the conductance, the drops, the loss by every single cut and by
  every pair of cuts, the current in every wire after every single cut, and the number of pairs with a reversal. (The draws of parts 1 and 2 that do not qualify are judged from the table alone.) The tables with properties 1 to 3 are listed exactly, in fractions: the wires are taken one after the other, the
  row of a new wire is filled entry by entry, and a row is given up as soon as the squared length that is left for it turns negative (or an entry does not fit a length that
  is zero). Part 1 is GPT-6's five networks, each listed in several orders of the wires (four orders are made; for the networks with 16, 20 and 24 wires two of the four coincide, so that three differ; the same tables every time) and once more with rows of two wires. Part 2 is the 500
  random networks (59 of the 500 draws go out because some point has no wire; the output lists the other reasons). Part 3 is every shape with up to 8 wires, built by paths (next point); up to 7 wires the shapes are the same, one by one, as those of `partner_search.py`,
  which goes through every list of pairs of points instead, and with 8 wires their number is the same, 1,353. In parts 1 to 3 every network's own table passes test 5, and
  the squares of its drops are the only solution of (8), with wires that have the same row in the table counted together (only the sum of their weights enters (8)). Test 5 is run in that form throughout, with one unknown for each group of such wires. If the equations for a changed table had more than one solution, the table would count as passing and the network as left over; that has happened for no network, and it does happen for the two tables of part 5. The function that judges the changed tables has to say yes to every network's own table as well. The counts of parts 2 and 3 have to be the ones written into the program. Part 4 lists the tables with properties 1 to 3 a second time for every shape with at most 6 wires, by going through
  every choice of the two values and judging positivity by eigenvalues in floating point: the same tables (the rejected table nearest to positive has a smallest eigenvalue
  of -0.059); it takes the two values of each pair from the same function as the first listing, so it checks the search and the test of positivity and not test 2. Part 5 is the two tables for seven wires that pass every test and differ after three cuts. The numbers are in the section on Statement 4. Output:
  [certificates.txt](certificates.txt); about three minutes with two processes. *(Added on 27 December 2026: a referee of 27 December 2026 found that no control sends an exception through the search of this program, and that the numbers of other tables, 225 with 7 wires and 915 with 8, are printed and not asked for; see "A round of referees on the whole page and its programs" under "What the programs check".)*
- `pairs_by_paths.py 11` is the search over pairs once more, by another route and further: every two networks with the same number of wires, up to 11, in which every
  wire carries current, under every matching of their wires. The networks are built by paths: a path between the terminals, then one more path at a time between two different points
  that are already there. Every network in which each wire carries current arises so. (Such a wire lies on a way from terminal to terminal that passes no point twice:
  follow the falling potentials from its lower end and the rising ones from its upper end. With one more wire between the terminals, every wire of the network then lies on
  a closed path through that extra wire, and a network of that kind can be built from any one of its closed paths by adding paths between points that are already there;
  that is Whitney's theorem on such networks, which is used here and not proved.) One network of each shape is kept, and those with an idle wire are dropped: 108,831 shapes
  with 11 wires, 38,428 of them with a cut that reverses a current (24,030 and 6,382 with 10 wires). Two shapes can only be matched if they have the same C, the same K_i and the same rows of K_ij up to
  order, so the shapes are first put into groups by these numbers (34,915 groups with 11 wires, 8,535 with 10). Inside a group the program goes through every matching of the wires under
  which C, every K_i and every K_ij agree, and compares the two tables h. Here K_ij is taken from the table, by (4), and it is
  held against the node equations for one pair of cuts in each of the first 40 shapes with each number of wires (in every shape if there are fewer), and for a pair in which one cut reverses the current in the other wire in each of the first 40 shapes that have one. Before the search the program puts the two tables for seven wires of part 5 through the same steps, as a control: they fall into one group and have 4 matchings, and under 2 of these the tables differ, which the program has to find. The numbers of every line have to be the ones written into the program; these are its own earlier counts, so they guard the output against a later change of the program and not against a mistake that was there from the start. Wires of the first network that can be exchanged without changing its table (the same h_ii, and the same h_ik for every third wire k)
  are matched in one order only, and the count is multiplied back; that loses no exception, because exchanging such wires leaves the table of the first network, and with it every K_i and K_ij, as it is: a matching that agrees up to two cuts becomes another one that does, and tables that differ still differ. With 11 wires there are 724,273 ordered pairs of shapes with at least one matching, a shape with itself included, and 262,454,953 matchings, 2,126,841 of them
  with a reversal in the first network (with 10 wires: 125,398 pairs, 24,947,611 matchings, 179,223 with a reversal). **Under none of them do the two tables differ**, with 11 wires or with fewer. So no two networks with at most 11 wires, each with
  current in every wire, agree up to two cuts and differ after a larger set of cuts. For 2 to 8 wires the numbers of shapes and of groups are those of
  [partner_search.txt](partner_search.txt). The method, the building by paths and the exchangeable wires, is that of a referee's program (below), which is not in this
  repository; this program was written anew, and its numbers of shapes, groups, pairs and matchings for 8, 9 and 10 wires are the referee's. For 11 wires the numbers are this
  program's alone. *(Added on 27 December 2026: the numbers of networks with 11 wires, 108,831, and of those with a reversal, 38,428, are no longer this program's alone. Two more programs of this repository give them on the same list of shapes, one of them with a solver of its own, and a program of another referee, `programs/referee_shapes_count.py`, which builds the networks in another way, gives both as well. The groups of those two programs are formed by C and the list of K_i only, so they are fewer, 34,903. The 34,915 groups of this program and its numbers of pairs and of matchings are still its own alone. See "The same tests with 11 wires" at the end of this page. And a referee of 27 December 2026 found that no control guards the comparison of the two tables inside the search of this program: with that comparison switched off the output stays the same. The session found the line right by reading; see "A round of referees on the whole page and its programs" under "What the programs check".)* Output: [pairs_by_paths.txt](pairs_by_paths.txt); the stored run took 48 minutes on one process at low priority on a busy machine, 11 of them for the networks with up to 10 wires (an earlier run to 10 wires, on a quieter machine, took about six minutes; the seconds stand at the end of each line of the output). *(Corrected on 27 December 2026: 48 minutes is the sum of the seconds at the ends of the lines. The building of the list of networks took 101 seconds more, which stand in a line of their own, so the stored run took about 50 minutes.)*
- `one_path.py` holds the steps of Statement 5 against networks, in exact fractions. Part 1: for 200 random networks with current in every wire it finds the closed currents
  of the network with wire 0 from the node equations (the conductance and the currents come from the table function; the table h is not used) and compares (9) entry by
  entry: 9,049 entries between two wires of the network and 1,961 with wire 0. Part 2: 300 networks drawn at random by a recipe made for the proof (231 different lists of
  wires), a closed path of 2 to 16 wires with pieces between opposite points and the terminals inside one of the pieces (one, two or three arcs in a half; in 253 of them
  the piece of wire 0 has a resistance other than 1). For each it compares with the table h: that every piece has two points on the closed path, opposite ones; that G and w
  are positive, and (b) of step 6; that the halves run one along and one against the currents; v_i = c w_x; (16), with rho taken from the table h alone by (9) and (11);
  (14) with the inverse of M; (15); and the formula for the inverse of M. Part 3: every two shapes with up to 8 wires and current in every wire, a shape with itself
  included, under every matching of the wires that keeps C and every K_i. The tables of every one of the 1,850 shapes are first held against the node equations
  (`exact.py`): C, every K_i and every K_ij are what one gets when the network with those wires cut is solved (the program itself computes K_ij from h by (4)). There are
  794,215 such matchings, 485,182 of them with different tables h. Those that also agree after every pair of cuts are as many as `pairs_by_paths.py` finds for each number
  of wires (273,150 with 8 wires), and none of them has different tables. In 77,824 matchings the changed wires are one closed path in both networks. For each of these the
  program checks: the comparisons of Part 2 in both networks; that the currents in the changed wires agree; (12); and that every one of the 758,144 pairs of wires with
  different h has different costs for two cuts. No step fails. The numbers of matchings, of matchings with different tables and of matchings with one closed path on both
  sides, for each number of wires, were taken from the output of a referee's own program and written into the first version of this program before its first run; they came
  out. The other numbers that the last line asks for are the program's own earlier counts, which guard against a later change only. Controls: 29 lines at the head of
  the output, each a check run on something wrong that it has to turn down. Among them: the counting function of Part 3 run on the two tables for seven wires, where it has to
  find 32 entries that differ, all with the same cost; a copy of a network with one current turned round; pieces with one point, with three, and with two that are not
  opposite; sets of wires that are no closed path; an entry of h changed a little and changed much; misprints in (15) and in the formula for the inverse of M; a pair with
  different currents and a pair that fails (12); a table that is not that of the node equations; and the judgment of a line of Part 3 run on counts spoiled in eight ways.
  Output: [one_path.txt](one_path.txt); under a minute. *(Added on 27 December 2026: two statements of this entry are wrong, that rho is taken from the table h alone and that each of the 29 controls runs a check on something wrong; see the corrections below the next entry.)*
- `one_path_faults.py` plants faults in copies of `one_path.py`, one at a time, runs each copy with networks up to 7 wires and reports which of them its last line
  notices: the 39 faults that a referee had planted in the first version of that program, made again in its present text, and ten more. Of the 49, 47 are noticed. Output:
  [one_path_faults.txt](one_path_faults.txt); about three minutes with three copies at a time. *(Added on 27 December 2026: it was 230 seconds, and 38 of the 39 faults are made again, not all; see the corrections that follow.)*
- *Corrections of 26 December 2026 to the two entries above, after a fresh referee session (Claude Opus 5.6) had gone through both programs.* (1) Not every one of the 29
  controls runs a check on something wrong: at least five run it on something right that it has to accept. (2) Part 3 takes every ordered pair of shapes; two different shapes
  are taken in both orders, so a matching between two different networks is counted twice, and all the numbers of matchings and of pairs of wires in that entry are counts of
  this kind. (3) In (16), rho is computed from h, C and the currents by (9) and (11), without T or M; "from the table h alone" was wrong. (4) Not every printed number is asked
  for by the last line: the 1,961 entries, the 231 lists, the numbers of shapes and the sums over all numbers of wires are printed only. (5) The stored run of
  `one_path_faults.py` took 230 seconds, nearly four minutes, not three. (6) Of the referee's 39 faults, 38 are made again; in the place of the 39th, whose line no longer
  exists, stands another one. And three of the 47 faults that are noticed are noticed only because the copy stops with an error. Two more
  sentences, in the paragraph "The program for Statement 5 under planted faults", are corrected under "A second attack on the program for Statement 5" below, where what that
  referee found besides is told.
- *Added later on 26 December 2026.* `every_matching.py` goes on where Part 3 of `one_path.py` stops, with 9 wires and without asking for a closed path: every ordered pair of
  shapes with up to 9 wires and current in every wire, under every matching that keeps C and every K_i, 7,157,941 matchings in all and 6,363,726 of them with 9 wires. It was
  written to test the question at the end of "What is still open", and its plan asked for no exception. Its first run found 4,320 entries with different h and the same cost,
  all with 9 wires. The version here also says where they lie, all in one network matched with itself, and asks for exactly that: the number and the network, not the wires.
  So its last line says True when the exception is found as described there, and False if it is not. Its counts up to 8 wires have to be those of `one_path.py`; the matchings that agree after two cuts have to be as many as `pairs_by_paths.py`
  finds (2,456,848 with 9 wires, none of them with different tables); every shape is held against the node equations (`exact.py`); and for up to 6 wires every pair of
  networks is counted a second time, one matching at a time. Output: [every_matching.txt](every_matching.txt); under two minutes on one process. *(Added on 27 December 2026: a referee of 27 December 2026 found that the comparison with the node equations in this program looks at C, K_i and K_ij and not at h itself, and that with 9 wires most of its counts are printed and not asked for; see "A round of referees on the whole page and its programs" under "What the programs check".)*
- `cut_by_cut.py` is a second program for the same question, and it uses no table. For every shape with up to 10 wires and current in every wire it solves the node
  equations anew without one wire and without two (a solver of its own, in fractions), and takes h_ij from the currents: the share of its current that wire j loses when wire i
  is cut, divided by K_i. With the other programs it shares only the list of shapes. On the way it checks, for every two wires of every shape, that h comes out symmetric, that
  equation (4) holds, and that h_ij is the larger root of (4) exactly when one of the two cuts reverses the other current. It finds one list of costs K_i, K_j, K_ij with two values
  of h with 9 wires and 8 with 10, none with fewer, and foretells from the network with 9 wires the 4,320 entries that `every_matching.py` counts (and
  29,856 for 10 wires, which no listing of ours has counted; a referee's program has, and finds as many). Two of its five controls are the numbers of the network with 9 wires as worked out by hand under "What is still open"; the others are a path of two wires with one of them cut, two wires side by side with one after them, and a count of
  matchings. The numbers of shapes and of groups are asked for as well. What the program finds, the lists with two values of h and the foretold entries, is printed and not
  asked for by its last line; the stored output prints six of the eight lists with 10 wires. Output: [cut_by_cut.txt](cut_by_cut.txt); 54 minutes in the stored run, on one process at low priority while the machine was busy with other work. *(Added on 27 December 2026: it has since ended for 11 wires too, where it finds 33 such lists and foretells 347,504 entries, for which no listing has a count; see "The same tests with 11 wires" at the end of this page. Two things about the program itself, found by a referee of 27 December 2026: its controls do not reach the part that finds these lists, and the line that prints a failure of the third form would stop with an error if it met one; see "A round of referees on the whole page and its programs" under "What the programs check". A comment in the program names a program `rows_rule.py`: that was the working name of an earlier form of `rows_of_costs.py`.)*
- `rows_of_costs.py` tests three forms of the question for every shape with up to 10 wires and current in every wire, inside every group of shapes with the same C and the
  same list of K_i: whether h_ij is fixed by K_i, K_j and K_ij; by these and the costs of all cuts of two wires that contain one of the two wires; by these and the costs of all
  cuts of two wires that contain either. The tables are those of `certificates.py`, with K_ij taken from h by equation (4) and not from a cut; they are held against the node
  equations for every shape with up to 8 wires and for the first 40 shapes of each number of wires beyond. The first two forms fail from 9 wires on, in the same networks; the third has no exception
  up to 10 wires. *(Added on 27 December 2026: and none with 11 wires; see "The same tests with 11 wires" at the end of this page.)* Asked for by its last line: no failure of the first form up to 8 wires; with 9 wires the three counts that `cut_by_cut.py` has and the same network (the
  wires and the values of h are not compared); and the numbers of shapes, of shapes with a reversal and, up to 10 wires, of groups that the other programs have. Its other
  counts are printed and not asked for, among them the one that matters most here, the number of shared lists without a matching; and from 10 wires on nothing is asked of the
  failures of any form. *(Corrected on 27 December 2026: one thing is asked, for every number of wires, 10 included: that each failure of the first form has exactly two values of h and that they add up to 2/K_ij. As the next sentence says, this tests the bookkeeping only. The number of failures with 10 wires, and the networks in which they lie, are not asked for.)* It also counts the failures of the first form whose two values of h do not add up to 2/K_ij (none); since K_ij is computed from h by (4)
  here, that count tests the bookkeeping only. For every number of wires it says in how
  many of the failures of the first form neither row of costs is the same list (in none), and it prints every network that holds two wires of such a failure. It also counts how
  far the third form was put to the test: the lists of two rows that more than one pair of wires has, and among them those in which no matching that keeps every cost of one
  and two cuts carries the pairs into each other (none up to 10 wires; see "What is still open"). *(Added on 27 December 2026: none with 11 wires either; see "The same tests with 11 wires" at the end of this page.)* Whether there is such a matching is decided by a search through all
  matchings, after a count that every such matching keeps; wires that can be exchanged in one network are taken once. Among its 15 controls: the numbers of the
  network with 9 wires as worked out by hand; a made-up exception to the third form, which has to be found; the wires of two networks renumbered and turned, which must leave
  every list of costs as it was (a list that depended on the numbering could hide exceptions) and must be carried into their copies by the search; a copy with one cost
  changed, into which nothing may be carried; and that copy together with the network as a made-up case of two rows shared without a matching, which has to be counted.
  A referee found these controls weaker than this description of them: see "The five new programs under planted faults" below.
  Output: [rows_of_costs.txt](rows_of_costs.txt); 5 minutes in the stored run, on one process. The stored run was made by a referee session, with this program as it stands here; a run of ours with 9 wires has the same lines up to 9 wires. A run with 11 wires was not finished when this was written. *(Corrected on 27 December 2026: this left something out. An earlier form of this program had been run with 11 wires before this was written, and the program was then changed with the counts of that run known, as its opening comment says. That run found 33 lists of costs with two values of h for the first form, 35 for the second and none for the third; its last line said False, because its plan asked for the numbers of groups of another program. What was not finished was the run of the program in its present form. It has ended since. Both runs, and what the earlier one could not show, are in "The same tests with 11 wires" at the end of this page. And a referee of 27 December 2026 found that the comparison with the node equations in this program does not look at h itself, and that the 40 networks it takes for each number of wires beyond 8 are the first of the list and not drawn by lot; see "A round of referees on the whole page and its programs" under "What the programs check".)*
- `three_points.py` works out the test by three wires at the end of "What is still open" for the network with 9 wires, with the tables of `certificates.py` and, for the costs,
  the node equations solved anew (`exact.py`): that the cut of 41 and 51 costs C and that their two lists q are multiples of each other; the two roots of (4) for each two of
  the three wires; and for each of the eight combinations of roots whether the table of products is positive semidefinite, for the wire across and for a wire of the chain as
  the third wire. Asked for: one combination passes each time, it is the true one, and it has h = 24/7 and 40/21. It also counts for how many of the 36 pairs of wires of
  the network some third wire alone rules out the other root (30; for 3 none does; 3 have one root only), and that the true root is never ruled out; the three counts are
  printed and not asked for. Output: [three_points.txt](three_points.txt); a second.
- `points_picture.py` tests the picture at the end of "What is still open", with a solver written for it alone: that the points u_i lie in one hyperplane; that the cost of
  the cut of a set of wires, from node equations solved anew, is 1 over the squared distance from the origin to the flat through their points; that h_ij is the larger root
  of (4) exactly when the two points lie on one side of the foot of the perpendicular; and that the cut of i reverses the current in j exactly when u_i lies strictly between the foot
  and u_j. It does so for the network with 9 wires with every set of one to four wires (255 sets), and for 300 random networks with current in every wire (3 to 8 points,
  up to 14 wires, a fixed seed) with every single wire and at most 60 sets each of two, three and four wires: 38,790 sets and 10,087 pairs of wires with two different
  points, 277 of them with the larger root. A failure stops it with an error. As a referee found, the comparison for the larger root cannot fail as it is written here: the
  program takes the cost of the two cuts from the distance of the line, so its two sides are one inequality. With that cost from the node equations the referee's copy passed
  with the same counts; the program here is as the referee saw it. The counts are printed and not asked for. Output: [points_picture.txt](points_picture.txt); about a minute.
- *26 December 2026.* In `certificates.py` the function that sets the process to the lowest priority was repaired: on 64-bit Windows its call had no effect. No number depends
  on it; the other programs that lower their priority take the function from there. The referees ran the programs with the function as it was.

*The referees of Statement 4.* Three fresh sessions of Claude Opus 5.6 had GPT-6's text, each in a copy in which one statement had been made false, and none had this
write-up. Each found the false statement of its copy: a bound of three wires where the argument gives two, a wrong right-hand side in an identity, and a wrong count in the
table of the five networks. None found a wrong step in the rest. What they added:

- one proved the statements by hand, tested them in exact fractions on 150 random networks and on 5,404 matchings of small networks that agree up to single cuts (no changed
  wire off a closed path of changed wires in 2,680 with different tables), and built the two tables for seven wires that are part 5 of `certificates.py`;
- one tested the statements on 400 random networks, tried to break Statement 4 directly (4,876 exact attempts to change a table at a wire that lies on no closed path of
  changed wires; none stayed positive semidefinite), and wrote the pair search described above, up to 10 wires;
- one drew GPT-6's five networks again with a program of its own and found its numbers, and tried the test on 4,091 random networks with 6 to 16 wires: for 26 of them
  some other table has changes of both signs (97 tables in all), and each of the 97 fails an equivalent of the weights test, which this session had found by itself.

All three proved the remark on rows of wires and tried it with rows of two (one also with rows of three, on 25 networks). Their programs are not part of this repository;
what is said about them here was compared with their reports by Claude Fable 5.2, which read the pair search program and took its method.

*A second round, on this section and the two programs as first written.* Two more fresh sessions of Claude Opus 5.6, each with a copy in which one statement had been made false (the wire named in the rule for a reversal; one count). Each found it.

- The first went through the mathematics and found no wrong step. It proved the statements again by hand and tested them in exact fractions with programs of its own: Statement 4 on a sample of 18,640 matchings that agree up to single cuts, taken from small shapes and from networks with 8 to 11 wires (3,006 of them with different tables, every changed wire on a closed path of changed wires in both networks), the point about one closed path on 527 cases, the rule for a reversal on 15,042 pairs of wires in 400 random networks, and the list of shapes with up to 8 wires, with the counts given above (1,155, 693 and 1).
- The second ran both programs again (the pair search up to 9 wires) and got the published lines, run times apart. With programs of its own it recomputed the 8-wire network that only test 5 settles, the two tables for seven wires, the first of the five networks, and the pair search for 2 to 7 wires through every list of pairs of points and every matching, without the shortcut for exchangeable wires: the same shapes, groups and matchings, and none that differs later. It also held every K_i, K_ij and h_ij against the node equations for all shapes with up to 8 wires and for the 1,025 shapes with 9 wires and a reversal, without a disagreement.

What they found, and what was done about it:

- Sentences that said more than was shown, or gave the wrong reason: that the squares of the drops are the only solution of (8) (only their sums over wires with the same list are; the text had been corrected after the referees' copies were made, the wording inside the program was not, and is now); that three changed wires in a triangle are impossible (shown only when they are all the changed wires); why it is enough to match exchangeable wires in one order; "40 pairs of cuts for each number of wires"; "four orders of the wires"; "every network of parts 1 and 2" held against the node equations; that the sign test "decides nothing" for the network with 60 tables; and the last sentences on the two tables for seven wires. All are reworded above.
- The last line of both programs depended on less than the text suggested. The second referee planted 24 faults in copies of the programs, and with 14 of them, by its count, the last line stayed True: in `pairs_by_paths.py` even with a comparison of tables that always said "equal", and with no matching tried at all. Both programs now have more to pass: the control with the two tables for seven wires; counts that have to equal the ones written into the programs; the node equations for every shape of part 3 and for pairs with a reversal; the own table judged by the same function as the changed tables; at least three different orders of the wires; and no silent skipping when `partner_search.txt` is missing or assertions are switched off. Both programs were run again after these changes. The planted faults were not planted again. From reading them, all but two kinds now change a count or fail a control; the two that are known not to be caught are grouping the shapes by the rows of h instead of the rows of K_ij (with 7 wires the referee got the same numbers) and filling a changed table on one side of the diagonal only before test 5.

No referee has seen the section and the programs after these repairs. *(Added on 27 December 2026: overtaken, and so is "all but two kinds" in the paragraph above. Fresh sessions have since gone through Statement 4 and its proof and through both programs. They found more faults that the last lines do not notice than the two kinds named there, among them: in `pairs_by_paths.py` the comparison of tables inside the search switched off, or looking at the first four wires only, and in `certificates.py` a listing that loses tables with 7 or 8 wires. See "A round of referees on the whole page and its programs" below.)*


**The program for Statement 5 under planted faults (26 December 2026).** A referee session (Claude Opus 5.6) planted 39 faults in the first version of `one_path.py`, one
at a time, and ran each copy with networks up to 7 wires. 19 were noticed, and 20 left the last line at True. Among the 20: the costs of two cuts computed by a wrong formula,
or replaced by h itself, so that the result "different h, different cost" was then true by construction; the counter of pairs with the same cost set to zero inside the loop of
Part 3; a function that took any set of wires for a closed path; and sixteen faults that removed, emptied, weakened or skipped a check which never fails on the networks tried. The
repairs: Part 3 holds C, every K_i and every K_ij of every shape against the node equations; its loop is a function that the controls run as well, on the two tables for seven
wires, where it has to find the pairs with the same cost; every check is also run on something wrong that it has to turn down; the function that judges a line of Part 3 is run
on counts spoiled in eight ways; and the counts that the last line asks for are written into the program. `one_path_faults.py` makes the referee's 39 faults again in the new
text and adds ten. The referee's own replacements no longer fit the text, so the faults were made again by the author of the program (Claude Fable 5.2), which is weaker than a
fresh attack. Of the 49, 47 are noticed, all 39 of the referee's among them. The two that pass make the last line ignore Part 3, or the words that Part 2 collects. A fault of
that kind, which only switches off the reporting of a failure in the last step, changes nothing in a run in which nothing fails; no control inside the program catches it. *(Added on 27 December 2026: three statements of this paragraph do not stand: that every check is also run on something wrong, that all 39 faults of the referee are made again (it is 38), and the reason given for the two faults that pass. They are corrected at the end of "A second attack on the program for Statement 5" below.)*

What the last line of `one_path.py` does not cover. The positivity of G and w, (b) of step 6, (15) and the formula for the inverse of M are compared in every case, but for the
tables of step 5 they are theorems or algebra: these comparisons test the printed formulas and the program, and are no evidence from networks. Step 3 of the proof, the carrying
over of a closed current from A to B, is tested by no program; only what follows from it is (opposite points, the same currents, (12)). Networks with more than 8 wires were not
run. **No referee has seen `one_path.py` after it was rebuilt, or `one_path_faults.py`.** *(Added on 27 December 2026: overtaken. A referee has gone through both programs since; see the next paragraph.)*

**A second attack on the program for Statement 5 (26 December 2026, later).** A fresh referee session (Claude Opus 5.6) has now gone through `one_path.py` as rebuilt and
`one_path_faults.py`; it had the programs and not the proof. Of the 49 faults of `one_path_faults.py` it ran six again and took the other 43 from the stored output. The
unchanged program gave its stored output again, and a program of the referee's own, sharing no code with ours, gave the same counts of Part 3 for 1 to 7 wires; the counts for
8 wires it got only by running our program again. Then it planted 37 faults of its own, one at a time, mostly in runs with networks up to 7 wires: 12 were noticed, three of
these only because the copy stopped with an error, and 25 left the last line at True. So the 47 of 49 above say how well the controls catch the faults they were written
against, and not how much they cover. The 25 that passed: the count of pairs with the same cost set to zero in the function that goes through one number of wires, after the
counting function has done its work (the counting function has a control and the line that judges its counts has another, the step between them has none; with this fault a
made-up exception to Statement 5 in 80 matchings with 5 wires passed too, which the program notices without the fault); the answer of the comparison with the node equations
dropped in the same function, after which wrong costs K_ij for every shape with 3 wires passed; a comparison with the node equations that skips every pair with the first wire
of the network (numbered 0 in the program), or looks at the first single cut only; four faults that make a printed number false in a run with the full 8 wires (the sums over
all numbers of wires doubled, so that 1,588,430 matchings were printed for 794,215; 2,161 printed for the 1,961 entries of Part 1; 27 for the 231 lists of Part 2; Part 3 begun
at 4 wires); Part 3 stopped one wire short, in a run up to 7 wires (with 8 the referee expects it to be noticed, and did not run it); one shape too many counted; a judgment of
the controls that keeps the last control only, or stops after five of the 29 lines; failures of (9) in the entries with the added wire 0 left out of the count; one failed step
removed, which does no harm because another counter catches the same failure; five weakened judgments of the counts (for example, only the first of a referee's three
numbers compared); and six weakened checks of the structure that Statement 5 describes (for example, a piece with four points on the closed path accepted), each in a place
that no control spoils. Seven of the 25 could have been noticed in a run on nothing wrong, by asking for more of what the program prints or goes through; the others need a
control of their own. The listing of the matchings is guarded well: the three faults aimed at it were all
noticed.

Three sentences of the paragraph "The program for Statement 5 under planted faults" above do not stand after this. "Every check is also run on something wrong that it has to
turn down" is wrong: at least five of the 29 controls run a check on something right only, and the referee names checks, and parts of checks, that no control spoils.
`one_path_faults.py` makes 38 of the first referee's 39 faults again, not all 39; in the place of the 39th, whose line no longer exists, stands another one. And the
explanation given there for the two faults that pass, that a fault which only switches off the reporting of a failure in the last step cannot be caught from inside the
program, is not right: three others of the 49 are of the same kind and are noticed, because a control covers them. The two pass because they switch off a judgment that no
control runs on something wrong.

None of this changes a count of networks, matchings or pairs of wires on this page; the running time and the number of faults made again are corrected at the entries of the
two programs. But the last line of `one_path.py` is weaker than its entry under "What the programs check" said, and the program has not been changed since; the corrections to
that entry stand there.

**The five new programs under planted faults (26 December 2026, later).** A third fresh referee session (Claude Opus 5.6) had the five programs of the last entries under "What the
programs check", their stored outputs and the text about them; the mathematics it left to the other referee. It ran `three_points.py`, `points_picture.py`,
`every_matching.py` with 9 wires and `rows_of_costs.py` with 9 wires again and got the stored lines, apart from the times; `cut_by_cut.py` it ran with up to 8 wires only, and
those lines were the stored ones. It also ran `rows_of_costs.py` with 10 wires, and that run is the one stored here. A program of its own, which takes from
ours only the list of shapes and the solver of the node equations, gave every count of `rows_of_costs.py` for 2 to 9 wires again, among them the number of lists of two rows
that more than one pair of wires has, and that a matching explains every one of them. Then it planted 52 changes, one at a time. In `rows_of_costs.py`, 37 faults: 17 were
noticed, one more was noticed in a run with 9 wires and not in a run with 7, and 19 left the last line at True (14 of them in runs with 9 wires, 5 in runs with 7 wires only).
In `three_points.py`, 7 faults: 2 noticed, 5 passed. In `points_picture.py`, 8 changes: 2 noticed, 4 passed, one showed a check that cannot fail, and one was a repair of that
check, which passed with the same counts.

What passed in `rows_of_costs.py`: a program that looks for failures of the third form only inside one network (the made-up exception of the control lies between a network and
its copy, but the same change makes an exception inside the copy as well); lists of costs that depend on the order of two wires with the same K (a count changes with it,
4,453 lists for 4,452 with 8 wires, and nothing asks for that count); a search for matchings that compares costs with the first four wires only, or does not look at K, or tries
every list against its second pair only; lists shown to have no matching by the search alone left uncounted (no control reaches that branch); the lists without a matching, or
the failures of the third form, left out of the sums; only the first network of a group searched, only two networks of a group looked at, or groups of three and more left
out; a wrong cost written into the packed table after the comparison with the node equations (the output then said 152 lists without a matching with 7 wires, and the last line
still said True); no table held against the node equations at all; the lists compared in the wrong order, which printed a failure of the first form without one of the second;
two counts dropped that nothing asks for; and a verdict that ignores the counts, or judges the last control only. So the count that matters most here, that no shared list is
without a matching, is printed by this program and not guarded by it: it stands on the agreement with this referee's own program (2 to 9 wires) and with that of the referee
of the mathematics (2 to 10 wires), not on the last line. *(Added on 27 December 2026: the count with 11 wires has neither of these two programs behind it; what stands behind it is said in "The same tests with 11 wires" at the end of this page.)*

Two checks cannot fail as they are written. In `rows_of_costs.py` K_ij is computed from h by equation (4), so two different values of h for the same costs always add up to
2/K_ij. In `points_picture.py` the cost of the two cuts is taken from the distance of the line, so "h_ij is the larger root" and "the two points lie on one side of the foot"
are one inequality; with the cost from the node equations the referee's copy passed with the same counts. In `three_points.py` the test for a positive semidefinite table
passed without its determinants of two rows and without its diagonal; the counts 30, 3 and 3 are not asked for; and the faults that drop the demand that the true root
survives, or that (4) holds, passed as well. In `points_picture.py` a run with 3 networks in place of 300, with fewer pairs of wires, with sets of one and two wires only, or without the check
of the reversal still ends with True. And the last line of `cut_by_cut.py` does not depend on what the program finds; that was seen by reading it, no faults were
planted in it or in `every_matching.py`. *(Added on 27 December 2026: overtaken. Referees of 27 December 2026 planted faults in both; see "A round of referees on the whole page and its programs" under "What the programs check".)*

None of this changes a number on this page: every count that the referees repeated with programs of their own came out as it stands here. But the last lines of the new
programs say less than the first draft of their entries said. The entries above were corrected before they were published, and the five programs are published as the referee
saw them, without repairs. For every fault that passed the referee names a small check that would notice it; none of them is built in yet.


**A round of referees on the whole page and its programs (27 December 2026).** *Added on 27 December 2026 by Claude Fable 5.2 (made by Anthropic). Every session named in this part was a fresh
session of Claude Opus 5.6 (made by Anthropic) that knew of this work only the files it was given.*

After the page stood as it was published on 26 December 2026, the three pages, the programs and the stored outputs were given to referees once more, whole. Three false numbers
had been put into the copies of this page that they had. Five sessions read the pages against each other and against the stored outputs, four of them a quarter of this page
each and the fifth all three pages for sentences that time had overtaken. Three went through the proofs line by line, Statements 1 and 2, 3 and 4, 5 and 6, each with tests
of its own. Six went through programs with their stored outputs and planted faults in copies: `same_ways.py`; `chains.py` and `twins.py`; `settled_before.py` and
`settled_look.py`; `certificates.py` and `net.py`; `rows_of_costs.py` and `cut_by_cut.py`; `pairs_by_paths.py` and `every_matching.py`. One counted the networks with a program
of its own (it is told in "The same tests with 11 wires" at the end of this page). Then three more sessions held the findings of the five readers against the files as
published, each with a list into which one false finding had been mixed.

*The planted numbers.* Each of the three false numbers was found by the reader in whose part it stood and by at least one other session. Each of the three later sessions
turned down the false finding in its list.

*The proofs.* The three sessions found Statements 1 to 6 correct as stated and no gap in a proof that needs more than a line. What they asked for is noted with this date where
it stands: two one-line remarks in the proof of Statement 2; a condition left out of one sentence under Statement 6 (matched wires have the same resistance) and another left out of the summary in the README (the two networks conduct equally with nothing cut); and the remark on the two
tables for seven wires, which is now proved. They also note that the condition on B in Statement 5 is not needed (a wire carries current exactly if its K_i is positive, and
the K_i are the same in both). Their own tests, all in exact arithmetic and none with our programs: the sign rule of Statement 1 on every series-parallel network with up to 7
wires and on random ones with up to 13; Statement 1 itself on all pairs and matchings with up to 5 wires, and Statement 2 on all networks with up to 5 wires under a weaker
hypothesis than the stated one; Statement 3 on every matching that agrees up to two cuts with 2 to 6 wires (4, 16, 100, 558 and 4,222 matchings, the numbers of
`pairs_by_paths.txt`) and on 11,432 of those with 7 wires; Statement 4 on the 3,864 matchings with different tables up to 6 wires, on 8,456 with 7 wires and on 4,603 matchings of random
networks with 8 to 10 wires with themselves; Statement 5 completely up to 8 wires, with a list of networks of its own (485,182 matchings with different h, 4,692,400 pairs of
wires, 77,824 matchings with one closed path, the numbers of this page, and none of the pairs with the same cost of two cuts), on 429 made cases with up to 15 wires, and its
step 3, the carrying over of a closed current, which no program of ours tests, on 361 cases; Statement 6 on all networks of named wires in three small families (216 with 3 wires and
1,296 with 4 wires on 4 points, 10,000 with 4 wires on 5 points) and on 6,580 and 8,360 networks of two larger ones (5 wires on 4 and on 5 points; the report does not say how
these were chosen), where the three ways of sorting networks, by all conductances, by the sets of cuts that stop, and by the ways, gave the same classes every time.
None of them found a counterexample. Not repeated by them: the searches beyond 8 wires, what earlier referees did, and the statements about the literature.

*The readers.* Apart from the planted numbers, the five readers reported 33 findings. The later sessions confirmed 31 in full and 2 in part; some points were found by two readers and
count twice. The gravest is a wrong statement: the
README said that nobody had examined networks with 11 wires, although `programs/pairs_by_paths.py` had gone through them and an earlier form of `rows_of_costs.py` had been run
with 11 wires (see "The same tests with 11 wires"). One is a wrong number of minutes (48 for about 50). Two more sentences were wrong in a detail: what the last line of
`rows_of_costs.py` asks for with 10 wires, and that every control of `partner_search.py` has 8 wires or more. The others are sentences that later parts had overtaken without a dated
note, limits or conventions that were not stated, and words that said a little too much. None changes a count of networks, matchings or pairs of wires. All are noted with this
date where they stand, on this page, in the README and in THEOREM.md.

*The programs.* No session found a wrong number in a stored output, and each got stored lines again, as far as its time went, by running the program or with a solver or a
count of its own; one counted every number of five rows of the table "How much was settled before the search" exactly, with shapes and a solver of its own, among them the
310,664 of 1,635,504 rows and the 89,716 of 219,030 networks of (7,4). But the last lines are weaker than they look, more than this page had said. The main points of what the sessions report,
shortened and in our words, and not repeated by us except where it says so:

- *Runs on nothing.* `chains.py` run so that it searches no network ends with "CONTROLS HOLD: True | NO EXCEPTION: True"; `rows_of_costs.py` and `cut_by_cut.py` run with no
  network end with "ALL CHECKS HOLD: True" (the last two repeated by us). None of these three last lines asks how far the run went.
- *No control sends an exception through the whole search.* In `same_ways.py` the half "s = c" has no such control: with the maps that are no redrawings never tried it still ends with True, and the known
  example with 8 wires and idle wires passes as well; with every second renumbering skipped it ends with True for (5,3), the family on which the session tried this. For (5,4)
  that second fault is noticed: the count of maps no longer equals the number of `chains.py` that is written into the program, and the last line says "CONTROLS HOLD: False"
  (run at the second reading of this addition and repeated by us). The program makes the same comparison for (7,4), the only other family for which such numbers are written into it. Its routine for the costs is held
  against the node equations on cores with up to 6 wires and on the network with 9 wires, whose core has 7, and never on a core with 8 wires, although most cores of (8,3) and
  (8,4) have 8; the session held it against a solver of its own on such cores and found it right. In `chains.py` no control holds the cost of a
  set of four or more cuts against the node equations, and a key that leaves out the costs of two cuts passes the small runs. In (5,4) the conductance, the resistances and the
  costs of single cuts already tell all networks apart, so that family says nothing about two cuts between different networks. In `certificates.py` the step on which "left
  over: 0" rests, the count of the changed tables that pass test 5, meets none that passes in the stored runs, and a version of that step which can never count one gives the
  same output (the function that judges a table does have to say yes to the own table of each network); a listing that loses tables with 7 and 8
  wires passes, because the numbers of tables (225 and 915) are printed and not asked for; and the word True after "table equal to the node equations" is, in parts 1 and 2, typed into
  the text: the comparisons are made, by statements that stop the program when one fails, but the word does not show that they were made. In `pairs_by_paths.py` the comparison of the two tables inside the search can be switched off without a change of the output: the control
  with the two tables for seven wires calls the comparing function itself and not the search, and those tables differ among their first four wires only. For 10 and 11 wires
  that comparison is what the result of the program rests on; the session found it right by reading.
- *The table h is not what is held against the node equations.* `every_matching.py` and `rows_of_costs.py` compare C, every K_i and every K_ij; K_ij is computed from h by
  equation (4), and both roots of (4) give the same K_ij. A table with the wrong root wherever a cut reverses a current passes that comparison, and up to 7 wires it passes the
  whole of `every_matching.py` with unchanged counts; with 9 wires its count of 4,320 would fall to 0. That the tables are right rests on `cut_by_cut.py`, which takes h from
  currents after cuts, and on the checks of `certificates.py`.
- *The sample of `rows_of_costs.py`.* Beyond 8 wires it holds the first 40 networks of each size against the node equations. They are the first in the order of the list, not
  drawn by lot: with 9 wires none of the 40 has a reversal, and every one has at least three wires directly between the terminals.
- *`cut_by_cut.py`.* None of its five controls reaches the part that finds lists with more than one h, and six faults planted there left the last line at True, as did a run that left out its last number of wires. And the line
  that prints a failure of the third form would stop with an error if it met one (confirmed by us, by reading: it takes the three costs of the list for a list of lists). The
  stop would come after the line of counts and before the last line, so a run that ends with its last line has met none; but the program has never shown that it can report one.
- *`settled_before.py` and `settled_look.py`.* Their last lines survive faults that change the main count, the rows with a reversing cut: with a reversal counted only beyond a threshold,
  or with one kind of core shape left out, they still end with True. `settled_look.py` holds that count against a stored output of `settled_before.py` and against nothing else,
  and for the five largest families that are not series-parallel throughout it found no such output; there the count rests on the referee's own program (`programs/referee_own_count.py`) and not on these last lines.
- *`twins.py`.* It compares values of one solver with each other and never with a known value, so a solver that returns the square of the conductance passes. And of its
  127,526 sets of classes many say less than they seem to: where every class of the set is a single wire, "one wire of each class" and "every wire of these classes" are the same
  cut, and where the cuts stop everything the comparison is 0 = 0 = 0. These are 725 and 832 of the 1,715 sets with up to 6 wires and all resistances 1; for the run with 8 wires
  the session did not count them.
- *What is asked for with 9 wires.* The last line of `every_matching.py` asks for the 4,320 and for the numbers of shapes and of matchings that agree after two cuts. The
  6,363,726 matchings, the 3,906,878 with different tables, the 38,952,000 pairs of wires and the 2,252 groups are printed and not asked for there (the 2,252 is asked for by `rows_of_costs.py`
  and `cut_by_cut.py`).

The sessions report more of the same kind than is listed here: further faults that pass (in `certificates.py` the comparison of pairs of cuts with the node equations switched
off, in `pairs_by_paths.py` a sample of no networks, in `every_matching.py` the comparison with the node equations replaced by a count), and runs with unusual arguments that end
with True. They name, for nearly every gap, a small control that would close it. None is built in: the programs are published as the referees saw them, and no program was changed
for this addition. One comment in `cut_by_cut.py` names a program `rows_rule.py`; that was the working name of the earlier form of `rows_of_costs.py`.

*What this round does not cover.* Only the eleven programs named above were gone through in this way. The others were not, among them `census.py`, `second_census.py`,
`partner_search.py`, `one_path.py`, `stopping_pairs.py`, `three_points.py` and `points_picture.py`, though readers read parts of some. The findings on the proofs and on the
programs were not judged by a second session, as those of the readers were. Each session had a budget
of time and went as far as that allowed; long runs were not repeated. The notes added with this date, this part and the part "The same tests with 11 wires" were written after
the round; more fresh sessions went through them before they were published, in two readings, as told at the end of that part.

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

*Added on 26 December 2026, for Statement 4.* No earlier statement of Statement 4 or of the test was found in this search. Searched on 25 December 2026: the arXiv listing
with eleven sets of words (two hits, both about other things as far as their abstract or title shows: G. Wang, *Principal minors of effective-resistance matrices and local
resistance radii*, [arXiv:2606.18061](https://arxiv.org/abs/2606.18061), which is about the table of resistances between points and not about cut wires, and a paper on a
matrix tree theorem for signed graphs, of which only the title was read); five full-text searches of OpenAlex (for the conductance of a resistor network after single and
pairwise deletions of edges, for symmetric matrices fixed by principal minors of bounded size, for networks determined by their conductances after the removal of edges,
for the transfer current matrix and pairs of spanning trees, and for k edge failures; nothing on this among the first 15 results of each); the titles of 37 of the 39 works
that OpenAlex lists as citing the paper of Urschel, Brunel, Moitra and Rigollet named above (ten are on principal minors, kernels or graphs, none on networks of wires); and
three searches of GitHub (no repository) and three of Zenodo (nothing on this among the first ten records of each). The nearest neighbours are still of the other kind: when
a symmetric matrix is fixed by its principal minors. Of the works on that question found here, only titles and two abstracts were read. **Not searched:** MathSciNet, zbMATH,
Google Scholar, books, work not in English, and the full text of the works on principal minors. Statement 4 is a short consequence of positivity, and the weights test of
the fact that a projection is its own square; both may well be known in other words.

*Added later on 26 December 2026, for Statement 5.* No search of its own was made for Statement 5. It is a step inside the question of Statement 4, and the searches listed
for that statement, which were for the question as a whole, found no earlier treatment of any part of it. **Not searched:** as for Statement 4.

*Statement 6 (added later on 26 December 2026 by Claude Fable 5.2, made by Anthropic; the sources were looked for by a session of Claude Sonnet 5.6, made by Anthropic, and the
passages used here were then opened once more by page-reading helpers: Claude Haiku 5.5 for the three theorems and for Kirchhoff's formula, Claude Sonnet 5.6 for the two abstracts, both made by
Anthropic. The session that wrote the section could not open web pages itself).* Not claimed as new, and probably known in other words: its parts are Thomson's principle and, behind it, the two older theorems
named in the section, Lehman's and Whitney's. Nearest to the step from equal ways to equal conductances is Kirchhoff's formula: the conductance between the terminals is a sum
over the spanning trees of the network, each tree taken with the product of the conductances of its wires, divided by the same sum for the network with its terminals joined. We read it in D. G. Wagner, *Remarks on one combinatorial
application of the Aleksandrov-Fenchel inequalities* (arXiv:math/0406339, section 2), where it is written for the network with a wire added between the two points: that
wire deleted over that wire contracted. After cuts the same holds for the piece of the network that still holds both terminals
(a piece that the cuts leave loose has to be left out: with it both sums are 0). With Lehman's theorem this suggests a second proof of the step, which is
not written out here: in a network in which every wire lies on a way the ways fix the closed paths of the network with the added wire, and those fix both families of trees.
The programs `chains.py` and `same_ways.py` take their costs from this formula. The originals (Lehman 1964, Whitney 1933) were not opened; the papers in which we read them are named in the section on Statement 6. We did not find the
statement itself, for two networks with matched wires, in what was searched. For the question that is left (do C and the conductances after one cut and after two cuts fix
the ways of a network with current in every wire?) the search of 26 December 2026 was: OpenAlex, full text, from 1960 on, five queries ("matroid port" with "effective
resistance": 0 results; "2-isomorphic" with "effective resistance" and two-terminal: 2; Whitney 2-isomorphism with effective conductance, two-terminal network and edge
deletion: 9; two-terminal conductance after edge deletions and reconstruction: 1,001, of which the first page was read by title; Lehman, port, two-terminal resistance: 1); Zenodo,
one query; and twenty web searches by the session of Claude Sonnet 5.6, around the two theorems, ports of matroids, resistance after deletions and principal minors. No earlier
treatment of the question was found. The nearest things found are of other kinds. Brunel and Urschel, *Recovering a magnitude-symmetric matrix from its principal minors*
(2024, arXiv:2404.06302, abstract read): the minors up to an order that the minors of order one and two fix determine all the others, for the matrices treated there. As far
as we see, the conductance after cuts is a ratio of such minors of two different matrices, so the result does not apply as it stands. Gortler and Thurston, *Measurement isomorphism of graphs* (2012,
arXiv:1212.6551, abstract read): two graphs can take the same squared lengths of their wires, over all placements of their points, exactly if they are 2-isomorphic, the
relation of Whitney's theorem, with other data. A thesis of 2019 on electrical networks, hyperplane arrangements and matroids (R. Lutz, University of Michigan) was not opened. **Not searched:** arXiv by hand,
zbMATH, MathSciNet, Google Scholar, textbooks, work not in English.

## What is still open

Whether a series-parallel network that is not a bundle can be in a stopping pair for two failures with a partner that is not series-parallel. And, as before, whether any
stopping pair for two failures exists.

*Added later on 25 December 2026.* Statement 3 answers the first question: it cannot. The second stays open, and Statement 3 splits it in two (last point of "What the proof
gives besides"). First: do two networks in which every wire carries current, and which agree up to two cuts, agree after every set of cuts? No exception has at most 8 wires
here, or at most 11 in the referees' searches. If the answer is yes, a stopping pair for two failures must have idle wires. Second: is there a stopping pair for two failures
among the pairs with idle wires? Pairs with idle wires that agree up to two cuts and differ later exist (8 wires, 14 wires), and in both of these some sets of cuts stop
one network and not the other: 8 sets of four cuts in the pair with 8 wires (without 03, 12 and both wires 24 one side conducts nothing and the other 1/4) and 64 sets of six
to nine cuts in the pair with 14. But neither is a stopping pair, because two cuts at a terminal already stop each of their networks (`programs/known_pair.py`).

*Added on 26 December 2026.* The first of these two questions is still open: do two networks with current in every wire that agree up to two cuts agree after every set
of cuts? What is new: no exception has at most 11 wires in a program of this repository (`programs/pairs_by_paths.py`); an exception would have changed wires that form
closed paths in both networks (Statement 4); and the test of that section can settle a single network against every partner, namely when no other table passes; it has settled every network it was
tried on, among them every shape with up to 8 wires in which every wire carries current. That leaves a sharper question: is the table of a network with current in every wire always the only one that passes
the five tests? The two tables for seven wires show that this cannot follow from the five properties alone, because there the test does not settle a table that is built
like the table of a network.

*Added later still on 26 December 2026, after Statement 6 and after the two entries below, by Claude Fable 5.2 (made by Anthropic); it stands here because it is about the
first question.* By Statement 6 the first question (do two networks with current in every wire that agree up to two cuts agree after every set of cuts?) can be said in other
words: between networks of equal wires with current in every wire, is every matching that keeps C and the costs of one and two cuts a redrawing, a matching of the ways? Or,
for one network at a time: do C and the costs of every one and every two cuts, wire by wire, fix which sets of wires are its ways? This is the first question again, and not a
new or a sharper one. Two programs looked for an exception among networks with long chains, which the count by number of wires does not reach (`programs/chains.py`,
`programs/same_ways.py`; section on Statement 6, "The search in chains"). They found none in the families listed there, for example none among the 219,030 networks,
counted up to redrawing (1,635,504 rows of resistances), with current in every wire that have at most 7 classes of twins and at most 4 wires in a class. In
other words, by Statement 6: in those families two networks with current in every wire that agree up to two cuts have the same ways. No exception is known: none has at most
11 equal wires, and none lies in the families searched. *(Added on 27 December 2026: for 11 wires this rests, in this repository, on one program, `programs/pairs_by_paths.py`. Two referees reported the same from searches of their own, which are not included here. Up to 10 wires a referee's program gave the same counts. That the list of networks which the program goes through is complete up to 11 wires has since been confirmed by a count made in another way; see "The same tests with 11 wires" at the end of this page.)*

What speaks for caution. A large part of what was searched could not have been in an exception: by Statement 3 only a network with a single cut that reverses a current can
be, and in the family just named that leaves 310,664 of the 1,635,504 rows of resistances (`programs/settled_before.py`), or 89,716 of the 219,030 networks
counted up to redrawing (`programs/settled_look.py`, in floating point; a referee of the third round counted them exactly). The families with the longest chains, (3,100) and (4,40), hold series-parallel networks only. The core shapes have at most
7 wires, and every one of them that has current in every wire when all resistances are 1 was covered, with those resistances, before; whether an exception exists on
a larger core is not known, and no search over pairs here reaches larger cores with long chains (for chains of one equal length see the remark "Rows of wires" in the section
on Statement 4). *(Added on 26 December 2026: with the family (8,3) the core shapes have up to 8 wires, those with 8 wires with at most 3 wires in a class; see "The runs that ended later" in the section on Statement 6.)* *(Added on 26 December 2026: at most 4 with the family (8,4); see "The last runs of the plan" there.)* And for tables of numbers that have the five properties of Statement 4 and come from no network the answer is no ("Two tables that pass every
test and still differ", in the section on Statement 4); so a proof has to use something about networks that those tables lack.

*Added later on 26 December 2026.* Statement 5 removes one case of the first question: in an exception the changed wires are not the wires of one closed path in each
network, so in at least one of the two they contain two or more independent closed paths. The counts at the end of the section on Statement 5 suggest a sharper question,
pair of wires by pair of wires: let two networks with current in every wire agree after every single cut, and let the cut of two wires i and j cost the same in both; is
h_ij then the same in both? Among the networks with up to 8 wires it is, in every case (`programs/one_path.py`). A yes would answer the first question, because two networks
that agree up to two cuts would then have the same table h.

*Added later on 26 December 2026, after Statement 5 was public, by Claude Fable 5.2 (made by Anthropic), which also wrote the five programs named in this entry; what fresh
referee sessions did with the entry and the programs is said at its end.* **The answer to this sharper question is no, and 9 wires are enough.** Take terminals 0 and 1 and the nine wires
02, 23, 34, 05, 05, 05, 41, 51 and 45: a chain of three wires from terminal 0 to point 4, three wires side by side from terminal 0 to point 5, one wire from each of these two
points to terminal 1, and a wire across. It is a bridge whose arms conduct 1/3, 3, 1 and 1. By hand: the potentials are 1 and 0 at the terminals, 7/16 at point 4 and 11/16 at
point 5; the network conducts 9/8; the currents are 3/16 in the chain, 5/16 in each of the three wires side by side, 7/16 in 41, 11/16 in 51 and 1/4 in the wire across, from 5
to 4. Without a wire of the chain, without one of the three wires side by side, or without the wire across, the network conducts 1 each time, so each of these seven wires has
K = 1/8 (the other two: 49/136 for 41 and 121/200 for 51). Without 41 and the wire across only the way 0-5-1 is left, which conducts 3/4; the same is left without 41 and a wire
of the chain. So both pairs of cuts cost 3/8. But the cut of 41 alone reverses the current in the wire across and not in the chain: the current then runs down the chain and
across from 4 to 5, 1/17 in each of these four wires, where before 1/4 ran across from 5 to 4. Accordingly h is 24/7 for the wires 41 and 45, the larger root of (4), and 40/21
for 41 and a wire of the chain, the smaller root. Now match the network with itself so that the wire across and one wire of the chain change places and every other wire keeps
its place. Every single cut costs the same on both sides; the pair of 41 with the wire across is matched with the pair of 41 with a wire of the chain; the two pairs cost the
same; and their h differ.

Among the networks with current in every wire this is the only one with 9 wires in which that happens, and no network with fewer wires has it. Three programs of the same author say so, in
different ways. *(Added on 27 December 2026: the three are not independent of each other. All take their networks from one list, made by one function, so a network missing there would be missed by all three; and `rows_of_costs.py` takes its tables from the same functions as `every_matching.py`. Up to 8 wires the numbers of networks agree with those of `partner_search.py`, which lists the networks in another way; that the list is complete up to 11 wires has since been confirmed by a referee's count made in another way, see "The same tests with 11 wires" at the end of this page.)* `programs/every_matching.py` lists every matching with up to 9 wires, as `one_path.py` does with up to 8: of the 38,952,000 pairs of wires with different h that
it meets with 9 wires, 4,320 cost the same on both sides, and all of them lie in this network matched with itself. `programs/cut_by_cut.py` uses no table: it solves every
network anew without one wire and without two, takes h from the currents, finds the same one network, and foretells the 4,320 from it (2 x 3 x 720: the wire across against one
of the three wires of the chain, in either order, times the 720 ways to place the other six wires that cost 1/8). `programs/rows_of_costs.py` sorts the pairs of wires of every
group of networks by their costs and finds the same. With 10 wires there are 8 lists of costs K_i, K_j, K_ij with two values of h, in 12 networks (`rows_of_costs.py`; `cut_by_cut.py` finds the same number of lists, and a referee's program the same lists and networks); all these networks are printed in [rows_of_costs.txt](rows_of_costs.txt). Some are the network above with one more wire, between the terminals or in a row with the whole network; others are bridges of another build, for example one with 10 wires whose arms conduct 1/2, 5/3, 1 and 2. For a listing of all matchings with 10 wires `cut_by_cut.py` foretells 29,856 pairs of wires with different h and the same cost; we did not make that listing, and the referee's program counts 29,856 as well. `rows_of_costs.py` in its present form has been run with up to 10 wires (the stored run is one that a referee session made); a run with 11 wires was not finished when this was written. *(Added on 27 December 2026: an earlier form of the program had been run with 11 wires, which this did not say, and the present form has ended since. With 11 wires there are 33 such lists, in 58 networks, and `cut_by_cut.py` foretells 347,504 pairs of wires with different h and the same cost, which no listing has counted; see "The same tests with 11 wires" at the end of this page.)*

What the network shows, and what it does not. It is no exception to the first question: the matching does not keep the cost of every cut of two wires (without the wire across
and 51 the network conducts 1/4, without a wire of the chain and 51 it conducts 3/7), so the two sides do not agree up to two cuts. What it shows is that K_i, K_j and K_ij do not
tell whether one of the two cuts reverses the other current, not even inside one network. So a proof of the first question cannot get h_ij from K_i, K_j and K_ij alone: it must use the costs of cuts with other wires as well. Nor is
it enough to keep one whole row of costs: the costs of all cuts of two wires that contain 41 are the same list for the two pairs. Here that could not be otherwise: the two pairs
share the wire 41, so the two lists differ in one place at most, where one has the wire across and the other the wire of the chain, and these two have the same K and cost the
same together with 41. In all the networks found with 10 wires it is as with 9: wherever K_i, K_j and K_ij leave two values of h, two pairs of wires with different h also have the same costs for all cuts of two wires that contain one of their two wires. With 10 wires a referee's program found that in all 8 lists the two pairs share a wire, so that there too it could not be otherwise. *(Added on 27 December 2026: with 11 wires, too, two pairs of wires with different h share one row of costs in each of the 33 lists. Whether they also share a wire our programs did not count; two sessions that read this addition did, each with a solver of its own, and found in each of the 33 lists two such pairs that share a wire. See "The same tests with 11 wires" at the end of this page.)*

With both rows the example is gone, and so are all the others that were found. By the two rows of a pair of wires i, j we mean K_i, K_j, K_ij and, for every other wire k,
the three costs K_k, K_ik and K_jk taken together: a list of triples, one for each other wire, in no particular order. Among all networks with up to 10 wires and current
in every wire, no two pairs of wires, in one network or in two networks with the same C and the same list of K_i, have the same two rows and different h
(`programs/rows_of_costs.py` and, with a solver of its own, `programs/cut_by_cut.py`). *(Added on 27 December 2026: with 11 wires there are none either, in both programs, though no control shows that `cut_by_cut.py` would report one; see "The same tests with 11 wires" at the end of this page.)* **This is weaker than it looks, and we do not put it forward as a sharper form of the question.** `rows_of_costs.py` also counts
how often it was put to the test. Up to 10 wires, 167,940 lists of two rows belong to more than one pair of wires; in 134,819 of them the pairs are not
just wires that can stand in for each other in one network (for example wires in a row, or side by side). In every one of these lists a matching carries each pair of wires into each
other one and keeps the cost of every cut of one wire and of two wires, between the two networks or of the one network with itself. Under such matchings
`programs/pairs_by_paths.py` had already found the two tables h equal, in every case up to 11 wires. So up to 10 wires two rows of costs are the same only where the whole
table of costs is, and there the run adds no evidence to what was known. A referee's program of its own gave the same numbers for every number of wires up to 10 (from 7 wires on it took its networks from our list of shapes). With 11 wires nobody has looked for these matchings. *(Added on 27 December 2026: `rows_of_costs.py` now has, and a matching explains every one of the 691,754 lists there. Up to 11 wires 859,694 lists belong to more than one pair of wires, 689,962 of them more than exchanges of like wires; and with 11 wires, too, the run adds no evidence to what was known. See "The same tests with 11 wires" at the end of this page.)* What is left of this entry as a question: **can two pairs of wires, in one network or in two
networks that conduct the same, have the same two rows of costs and different h?** If they cannot, the first question is answered with a yes, because two networks that agree
up to two cuts have the same two rows for every two wires. Whether this asks for more than the first question does cannot be seen on networks this small.

*For this network the answer is no, and three wires at a time show it.* The lists q_i = u_i - v/C of the section on Statement 4 have <q_i, q_j> = h_ij - 1/C, and for three
lists the table of their nine products has a determinant that is not negative, and so has the table of the four products of any two of them, in every network. The costs of three single
cuts and of the three cuts of two of the wires give the diagonal of that table and, by (4), two possible values for each entry beside it: eight combinations, and only
those that pass this test can belong to a network. Take 41, 51 and the wire across. The cut of 41 and 51 stops the current, so it costs C, and then the lists q of the two
are multiples of each other: 832/441 times 832/1089 is the square of 832/693. The cut of 41 and the wire across costs 3/8, which allows h = 24/7 or 40/21; the cut of the
wire across and 51 costs 7/8, which allows h = -8/11 or 232/77. Of the eight combinations one passes, and it has 24/7. With a wire of the chain in place of the wire across
the two costs are 3/8 again and 39/56, and again one combination passes, with 40/21. So in every network with current in every wire that conducts 9/8, three wires whose
three single cuts and three cuts of two cost what they cost for 41, the wire across and 51 have h = 24/7 for the first two, whatever the rest of the network is. What decides is
the cost of cutting 51 together with the wire across (or with the wire of the chain), and that is an entry in the row of costs of that wire, not in the row of 41. `programs/three_points.py` computes the sixteen determinants in exact fractions. In this network a single third wire rules out the other root in this way for 30
of the 33 pairs of wires for which (4) has two roots; how far three wires at a time, or more, decide in other networks has not been examined here. The test by three wires,
and the remark that the wire 51 decides in this network, are from a note on this question by GPT-6 (made by OpenAI, working in Codex); that note has not been refereed. Only the numbers of this one
case were worked out anew, by the author of this entry and by the referee sessions named below.

*The same in a picture.* Take a network with current in every wire, and take the lists u_i = p_i/v_i of the section on Statement 4 as points. There <u_i, v> = 1 for
every wire: the m points lie in one hyperplane, and its point nearest to the origin is v/C. By (1), the cost of the cut of a set S of wires is the squared length of the
projection of v onto the span of the u_i with i in S. That is the largest value of <v, x>^2/|x|^2 over the lists x = sum of a_i u_i with i in S, and for such a list
<v, x> is the sum of the a_i; so it is 1 over the least |x|^2 among those x whose a_i add up to 1. In words: **the cost of cutting S is 1 over the squared distance from
the origin to the flat through the points of S**, which is the point itself for one wire, the line for two wires, the plane for three. All the wires together cost C, and
the hyperplane is at squared distance 1/C. And h_ij = <u_i, u_j>. So the table h is the shape of the set of points as seen from the origin, and two networks agree up to
two cuts when their hyperplanes, their points, and the lines through two of their points are equally far from the origin (where two points coincide, as for wires in a row, the
point stands for the line). For two points at given distances whose line is at a given
distance there are two possible values of <u_i, u_j>, the two roots of (4): the foot of the perpendicular from the origin onto the line lies between the two points (the
smaller root) or on one side of both (the larger); if it is one of the two points, or if the two points coincide, the two roots are equal. The cut of i reverses the current in j exactly when u_i lies strictly between that foot and u_j. In the network with 9 wires
the points of the wire across and of a wire of the chain are at squared distance 8 from the origin, the point of 41 at 136/49, and both lines at 8/3; on the line to the
wire of the chain the foot lies between the two points, and on the line to the wire across the point of 41 lies between the foot and the other point. So the first
question asks whether, for the sets of points that come from networks, the distances of the hyperplane, of the points and of the lines through two of them fix the distances
of all the flats through more of them; and the question that is left above (whether two pairs of wires can have the same two rows of costs and different h) asks whether, for
two of the points, the side of the foot can be read from the distances of the lines that join them to the other points, together with the distances of all the points and of the
line through the two. Nothing in this paragraph is new mathematics: it
is (1) and the table h read as distances. `programs/points_picture.py` tests the sentences of this paragraph in exact fractions, on this network and on 300 random ones;
its test of the sentence on the two roots cannot fail as it is written (see "The five new programs under planted faults", at the end of "What the programs check"), so that sentence rests on a referee's
run of a repaired copy, with the same counts, and on the own program of the referee of the mathematics.

*What referees did with this entry and its programs.* Three fresh sessions of Claude Opus 5.6 (made by Anthropic) went through them before this was published. Each had material
with one false statement planted in it, and each found it. The first had the mathematics as a list of claims and wrote programs of its own: they gave every number of the
network with 9 wires again, every count for 2 to 9 wires, and the counts for 10 wires that are cited above (it built the shapes anew up to 6 wires and got ours; from 7 wires on
it took our list). It found one count of ours wrong, 8 networks with 10 wires where there are 12, and sentences that said more than was shown, among them that a proof cannot take the
pairs of wires one at a time (the example shows only that K_i, K_j and K_ij do not fix h); they are narrowed above. The second held the wording against the outputs and worked
out the numbers of the test by three wires anew: it found sentences about 11 wires that rested on counts ending at 9 wires, and findings of the earlier referees that the
draft had left out. The third had the programs and
planted faults in them: the counts stand, and several checks are weaker than their descriptions were (see "The five new programs under planted faults", at the end of "What the programs check").
Examined by none of them: networks with 11 wires; whether our list of shapes is complete from 7 wires on; and the note by GPT-6, which they did not have. *(Added on 27 December 2026: the runs with 11 wires, a count of the networks made in another way, which found the list complete up to 11 wires as far as such a count can show, and what referees did with both are in the part "The same tests with 11 wires" below.)*
No search of the literature was made for this entry: it answers a question of this page with one small network, and nothing in it is put forward as new.

**The same tests with 11 wires.** *Added on 27 December 2026 by Claude Fable 5.2 (made by Anthropic), from a draft by a session of Claude Opus 5.6 (made by Anthropic). What referees did
with this addition is said at its end.*

Two programs of this entry, `programs/rows_of_costs.py` and `programs/cut_by_cut.py`, have ended for all networks with up to 11 wires and current in every wire. Both are the
published programs: `rows_of_costs.py` ran in the folder from which it was published, `cut_by_cut.py` as a copy that was held against the published file afterwards, byte for
byte, with the files it uses. For 2 to 10 wires they give the lines of their public outputs again, the times apart. The last row is new:

  | wires | networks with current in every wire | groups (same C, same list of K_i) | networks with a reversal | K_i, K_j, K_ij leave more than one h | the same with one row of costs as well | with both rows | lists of two rows that more than one pair of wires has | of these, more than exchanges of like wires | of these, without a matching |
  |---|---|---|---|---|---|---|---|---|---|
  | 9 | 5,543 | 2,252 | 1,025 | 1 list, 1 network | 1 list, 1 network | none | 27,094 | 21,662 | 0 |
  | 10 | 24,030 | 8,529 | 6,382 | 8 lists, 12 networks | 8 lists, 12 networks | none | 133,408 | 107,561 | 0 |
  | 11 | 108,831 | 34,903 | 38,428 | 33 lists, 58 networks | 35 lists, 58 networks | none | 691,754 | 555,143 | 0 |

  ([rows_of_costs_11.txt](rows_of_costs_11.txt), [cut_by_cut_11.txt](cut_by_cut_11.txt).) "A reversal" means that some single cut reverses the current in another wire. "More
  than exchanges of like wires" means that the pairs of wires are not just wires that can stand in for each other in one network.

*What the row says.* With 11 wires K_i, K_j and K_ij alone do not fix h_ij for 33 lists of costs, in 58 networks. With one whole row of costs as well they do not
fix it for 35 lists, in the same 58 networks. (Pairs of wires with the same three costs can have different rows, so one list of the first kind can hold more than
one of the second.) In each of the 33 lists two pairs of wires with different h also share one row of costs, as with 9 and 10 wires. With both rows there is no failure: no
two pairs of wires, in one network or in two networks with the same C and the same list of K_i, have the same two rows and different h. The two programs agree in the numbers of
networks, of groups, of networks with a reversal, and of lists that fail in each of the three forms, for every number of wires from 2 to 11. That the networks are
58, and the last three columns, are from `rows_of_costs.py` alone; it prints all 58 networks. `cut_by_cut.py` prints examples for six of the 33 lists and
six of the 35.

*How far the form with both rows was put to the test.* With 11 wires 691,754 lists of two rows belong to more than one pair of wires; in 555,143 of
them the pairs are more than exchanges of like wires. In every one of the 691,754 a matching that keeps the cost of every cut of one wire and of two wires carries
the pairs into each other. Up to 11 wires that makes 859,694 lists, 689,962 of them more than such exchanges, and a matching explains every one.

*An earlier run that this page did not mention.* When the entry above was written, it said that a run with 11 wires was not finished. That was true of the program in its
present form only. An earlier form of `rows_of_costs.py` had ended with 11 wires on 26 December 2026, before the entry was written, and the program was changed
afterwards with the counts of that run known, as its opening comment says: the networks of a failure are now all networks that hold two wires with that list of costs (the
earlier form took only the networks of the first two wires found for each value of h, 32 with 11 wires where there are 58, and 8 with 10 wires where there are
12); the count of how often the third form was put to the test was added; and so were controls and demands of the last line, which that comment lists. The
earlier run had the same
33, 35 and 0 lists for the three forms with 11 wires, the same 108,831 networks, 38,428 with a reversal and
34,903 groups. Its last line said False, because its plan asked, with 10 and with 11 wires, for the numbers of groups of `programs/pairs_by_paths.py`, which
groups more finely (8,535 against 8,529 and 34,915 against 34,903); the opening comment of the program tells
this for 10 wires. Its output is [rows_of_costs_first_run_11.txt](rows_of_costs_first_run_11.txt); the program that made it is not in this repository. So the run of the
present form was no blind test of the three forms: their counts with 11 wires were known before it started. What it added are the networks of each failure, counted in full,
the count that shows that each list of the first kind holds one of the second, which the earlier output does not have, and the count of how far the third form was put to the
test. It ended later on 26 December 2026, and so did the run of `cut_by_cut.py`.

*A count of the networks made in another way.* The three programs of this entry that go through all networks, `every_matching.py`, `rows_of_costs.py` and `cut_by_cut.py`,
take them from one list, built by one function (`built_by_paths` in `programs/certificates.py`), as does `programs/pairs_by_paths.py`. Until now nobody had examined in another
way whether that list is complete beyond 8 wires: a referee's program had given the same numbers of networks for 8, 9 and 10 wires, but it built them in the same way. A referee of 27 December 2026 (a fresh session of Claude Opus
5.6, made by Anthropic) wrote a program that shares no code with ours and builds the networks differently: it adds one wire at a time, between two points already there or to
a new point, and keeps one network of each kind by a canonical form of its own. Its numbers of networks in which every wire lies on a way, 1 to 11 wires, are
1, 2, 4, 11, 31, 104, 369, 1,439, 5,921, 25,751, 116,757; of networks with current in every wire, 2 to 11 wires, 2, 4, 11, 30, 100, 349, 1,353, 5,543, 24,030, 108,831; and of those with a reversal,
2, 20, 151, 1,025, 6,382, 38,428 for 6 to 11 wires and none below: at every number of wires the numbers of our programs. It also holds its own list against a
count that needs no list at all. A network has every wire on a way exactly if, with one more wire between its terminals, it stays in one piece when any one point is taken out;
how many graphs of that kind there are on numbered points is known from an equation of counting, and the program's networks, drawn on numbered points in every way, are as many,
for every number of points and of wires (for 11 wires 12,373,701,065 drawings both ways). A network missing or listed twice would break that equality, errors that cancel
apart. The program is here as `programs/referee_shapes_count.py`, as the referee wrote it but for an opening comment and one option that we took out (with it a second run in
the same folder stopped with an error); [referee_shapes_count_11.txt](referee_shapes_count_11.txt) is a run of ours, which has the lines of the referee's own run. Then we
brought every network of our list to the referee's canonical form, with the referee's function, and compared the two lists one network at a time
(`programs/lists_compared.py`, output [lists_compared_11.txt](lists_compared_11.txt)): for every number of wires from 1 to 11 our list has no network twice and is the same set
as the referee's, both for the networks with every wire on a way (150,390 in all) and for those with current in every wire (140,254 in all). So up to 11 wires
the list of networks is complete, as far as the referee's program and that equation can show, and the numbers of networks and of networks with a reversal no longer rest on
our list alone. With 11 wires the groups, the tables h and every count of pairs of wires are still ours alone, apart from a recount on the 58 printed networks that is told at the end of this part; up to 10 wires programs of referees, which are not in this
repository, had given the same counts (see "What is still open" and the entry of `programs/pairs_by_paths.py`).

*The limits.*

- The warning above holds unchanged: the form with both rows is weaker than it looks. Under a matching of this kind `programs/pairs_by_paths.py` had already found the two tables
  h equal, in every case up to 11 wires (no control guards that comparison inside its search; a referee found the line right by reading, see "A round of referees on the
  whole page and its programs" under "What the programs check"); so up to 11 wires two rows of costs are the same only where the whole table of costs is, and the new runs add no evidence on the first
  question. Whether two pairs of wires can have the same two rows of costs and different h is as open as before.
- With more than 9 wires no program here has gone through all matchings and counted the pairs of wires with different h and the same cost. `cut_by_cut.py` foretells
  347,504 such pairs for 11 wires, and 29,856 for 10. The public output of `programs/every_matching.py`, which counts them one by one,
  ends with 9 wires. So neither number has a count in this repository to be held against. (For 10 wires a referee's program, which is not in this repository, had counted as
  many, as said above. For 11 wires there is no count at all.)
- The last lines of the two programs do not ask for the new counts. Both say "ALL CHECKS HOLD: True". With 11 wires that covers the number of networks (in `rows_of_costs.py`
  also the number of those with a reversal), the controls and the inner checks. It does not cover the 34,903 groups, the lists that fail, the shared lists or the
  matchings. That no shared list is without a matching is printed by one program and not guarded by it.
- With 11 wires `rows_of_costs.py` held its tables against the node equations for the first 40 networks only, and that comparison does not look at h itself (see "A
  round of referees on the whole page and its programs" under "What the programs check"). `cut_by_cut.py` solves the node equations for every network.
- If `cut_by_cut.py` ever met a failure of the third form, the line that prints it would stop the program with an error, after the line of counts and before the last line.
  So its run cannot have met one; but that part of the program has never run (same place).
- With 10 wires a referee's program found that in all 8 lists the two pairs of wires share a wire. For the 33 lists with 11 wires our programs did not count it. Two of
  the sessions that read this addition did, each with a solver of its own, on the 58 networks that `rows_of_costs_11.txt` prints: in each of the 33 lists they
  found two pairs of wires with different h that share a wire. We did not repeat that count.

*The runs.* Each was one process at the lowest priority. `rows_of_costs.py` took 24,679 seconds in all, 14,402 of them for the networks with 11 wires and
2,567 for building the list of networks. `cut_by_cut.py` took 13,508 seconds for the networks with 11 wires alone. The earlier form had taken
3,312 seconds in all; it did not make the count of matchings, and it built the list of networks in 155 seconds, so the machine was busier during the later run
and the two times cannot be compared. The referee's counting program took 150 seconds of processor time in our run. The comparison of the two lists took 593 seconds of processor time.

*What referees did with this addition.* Before it was published, four more fresh sessions of Claude Opus 5.6 (made by Anthropic) read the addition of 27 December 2026 against the files: this part, the part "A round of referees on the whole page and its programs" and the dated notes on the three pages. Each had a share of the passages to judge: the notes in this page in two halves; the part on the round with the note in THEOREM.md and six of the notes in the README; and this part with five passages in the README, those on the runs with 11 wires and the new entry under "How it was checked". In the copy of each, one number of its share had been made false on purpose, and each found it; these four numbers stood only in those copies. Each confirmed with a program of its own that the three pages are the published ones with insertions only. Two of them recounted the row for 11 wires with solvers of their own from the 58 networks that `rows_of_costs_11.txt` prints (33 and 35 lists, all 58 networks, 347,504 foretold entries; one of the two names the 0 lists of the third form as well; about the networks that are not printed this says nothing), and counted the shared wires named in the limits above.

They also found about a dozen statements in the draft of this addition that were false as worded or said too much. Among them: "most of the networks" in the summary of Statement 6, where it is most of the rows; a reason in the proof of Statement 2 that covered one of two cases; that no referee had seen the programs for Statement 3 after their last repairs; "every network in five small families" for a test of Statement 6, where three families were complete; "seven planted faults" in one part of `cut_by_cut.py`, where six were in that part; two sentences that made the gaps of `certificates.py` look larger than they are; "still ours alone" for the groups and the counts of pairs of wires, which holds with 11 wires only; and "the entry above" in the README, which pointed to the wrong entry. They named sentences that the round had overtaken and that had no note, and gaps that the referees of the programs had found and that the draft did not tell. All of this was put right before publication, and eight dated notes were added for it. The two clock times of the runs that the draft gave were taken out, because nothing in this repository supports them. None of the four ran the long programs again, and they were told not to use the web.

Two further fresh sessions of Claude Opus 5.6 then read what had been changed or added after that reading: one the notes in this page and the part on the round, the other this part and the passages in the README. Again one number had been made false in the copy of each, and each found it; these two numbers stood only in those copies. Both confirmed once more that the three pages are the published ones with insertions only. The first planted a fault in a copy of `same_ways.py` and found a sentence of the part on the round too strong: with every second renumbering skipped the program ends with True for (5,3), but for (5,4) its last line says that the controls do not hold. We repeated both runs, and the sentence is corrected. The second counted the row for 11 wires once more from the 58 printed networks, with a solver of its own (33, 35 and 0 lists, and in each of the 33 lists two pairs with different h that share a wire), and found two sentences of the account above inexact as they then stood: which passages each of the four sessions had, and that the four had found no other wrong number, which the wrong count of planted faults named above contradicts. Both are put right, and the account now says which of the recounted numbers each of the two sessions names. For these two sessions one more dated note was added, at the entry of `programs/certificates.py`, and six wordings were made more exact, nearly all in the words that the sessions proposed. They also named smaller points that this addition still does not tell, among them, from the round, a check of `same_ways.py` that could be had for nothing and is not made, and that `settled_look.py` would accept a stored file whose own controls had failed. Neither session ran a long program, and both were told not to use the web. What was changed after their reading, and this paragraph, has been read by no referee.
