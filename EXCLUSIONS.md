# Stopping pairs for two failures: two kinds of pair that cannot occur

**AI-generated (models: GPT-6, by OpenAI, working in Codex, for both proofs; Claude Fable 5.2, by Anthropic, for this write-up and the test programs; Claude Opus 5.6, by Anthropic, as referee) and not peer reviewed.**
Added on 25 December 2026. The proofs are GPT-6's; they were worked through again by hand and are written here in other words, so mistakes in the wording are Claude Fable 5.2's.
No person has checked them. Please report mistakes in the issue tracker of this repository.

## What is asked

Networks of equal wires (conductance 1 each) with two terminals; a wire joins two different points. In a pair of networks the wires are matched one to one. Write C for the
conductance between the terminals, C_i for the conductance after wire i is cut and C_ij after wires i and j are cut. Two networks *agree up to two cuts* if C, every C_i and every
C_ij are the same in both, for matched wires. A *stopping pair for two failures* is a pair that agrees up to two cuts although some three cuts stop the first network completely and
no three cuts stop the second. In general, a stopping pair for k failures agrees after every set of at most k matched cuts, while some k + 1 cuts stop the first network and no
k + 1 cuts stop the second. The README, under "Open", says why such a pair would matter. For one failure such pairs exist; for two, none is known.

Here two kinds of pair are ruled out: two series-parallel networks, and a bundle of paths with any partner. Since a pair that agrees after every set of at most k cuts, with k
at least 2, agrees up to two cuts, both statements also rule out these pairs for more than two failures.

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

## Known before?

Neither statement is claimed as new. Three web searches on 25 December 2026 (for the sign of this difference under two cuts in series-parallel networks, for rebuilding such a
network from single and double failures, and around the theorem of Shannon and Hagelbarger) found no earlier statement of the sign rule or of the two statements. That is a thin
search, and both results are simple; the sign rule especially may well stand in the older literature on series-parallel networks. A known neighbour is the theorem of Shannon and
Hagelbarger: the resistance between two points is a concave function of the resistances of the wires (as stated in the abstract of V. Anantharam, *An information-theoretic proof
of the Shannon-Hagelbarger theorem*, [arXiv:2312.11404](https://arxiv.org/abs/2312.11404); the original paper was not opened). Bending of that kind does not by itself fix the sign of
D_ij, which is what the rule is about. **Not searched:** OpenAlex, zbMATH, Google Scholar, textbooks, work not in English.

## What is still open

Whether a series-parallel network that is not a bundle can be in a stopping pair for two failures with a partner that is not series-parallel. And, as before, whether any
stopping pair for two failures exists.
