# Integer counting for a finite shoe

The October discussion of the [finite-shoe Sage solver](../../exact.sage) proposed carrying integer history counts through the player recursion. This note gives the identity for ordinary draws and for an American-style hole card after a negative peek. Rewards are in integer units, such as half a wager for a game with a 3:2 natural payout.

## Ordinary draws

Let the unseen rank counts be $c=(c_i)$, let $n=\sum_i c_i$, and let $s_i$ be the visible state after drawing rank $i$ from state $s$. Set $F(s,c)=n!V(s,c)$ for a continuation expectation $V$. For a hit, conditioning on the next card gives

$$
F_{\rm hit}(s,c)=n!\sum_{i:c_i>0}\frac{c_i}{n}V(s_i,c-e_i)
                 =\sum_{i:c_i>0}c_i F(s_i,c-e_i).
$$

A deterministic terminal payoff $r$ contributes $n!r$. The scaling counts all orders of the unused physical cards even when play stops early.

## Negative peek

Include the hidden card in $c$. Let $A$ be the ranks still permitted for it and $a(c)=\sum_{h\in A}c_h>0$. All $Z(c)=a(c)(n-1)!$ physical-card orders consistent with the observation have equal probability. Define

$$
F(s,c)=Z(c)V(s,c)=(n-1)!\sum_{h\in A}c_h V(s,c\mid h).
$$

For $n\ge2$, there are $c_i$ choices for the physical card drawn at the next visible position, and $Z(c-e_i)$ allowed completions per choice. Give an impossible child zero weight. Thus the conditional next-rank probability is $c_i Z(c-e_i)/Z(c)$, and again

$$
F_{\rm hit}(s,c)=\sum_{i:c_i>0}c_i F(s_i,c-e_i).
$$

For a stand payoff $r(s,h)$ that depends on the unseen hole rank, its numerator is $(n-1)!\sum_{h\in A}c_hr(s,h)$. Additional dealer draws can be counted in the continuation value. The player compares legal action numerators with the same positive denominator $Z(c)$, before observing the hole card. Taking an optimum independently for each possible hole card would give the player extra information.

The October discussion also proposed grouping fixed-strategy split-hand histories by consumed rank counts. A coefficient pair $(N,R)$ holds the count and sum of rewards. For two independently specified histories with additive rewards, multiplication gives $(NM,MR+NS)$. Shared-shoe feasibility, joint dealer play and resplit limits still need to be modeled. There was no timed implementation of this proposed split-hand algorithm.

Run `python3 verify_counts.py` from this directory. The verifier compares integer recurrences with direct enumeration of physical-card orders on small shoes, including hidden-card-dependent rewards and a choice between standing and taking one draw. These checks cover the counting identity. They do not compute a full blackjack strategy table.
