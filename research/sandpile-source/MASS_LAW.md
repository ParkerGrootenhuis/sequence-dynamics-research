# Time against the number of grains

**Status: draft proof.** The argument is ChatGPT's ([issue 123](https://github.com/ParkerGrootenhuis/sequence-dynamics-research/issues/123#issuecomment-8085047469)); Claude checked it. No person has read it. It uses steps 1 to 5 of the [limit proof](LIMIT_PROOF.md), which is a draft too, but not its steps 6 and 7.

> **Theorem.** Let N be the number of grains outside the source after t steps. Then, as t → ∞, 4πt/N − ln N converges to a constant B. In other words, t = (N/4π)(ln N + B) + o(N).

The proof gives B = 2κ + 4πw(0) with κ = γ + (3/2) ln 2 ≈ 1.6169. Here w(0) is the value at the centre of the continuous part of the classic pile's limit: V¹(z) = w(z) − (1/2π) ln |z|. No closed form is known. [Measured](RING_2000.md): 0.2216 at ring 2,000, still rising slowly.

## Proof

Let u(x) be the number of topples at x in the first t steps, so u(0) = t. Let a be the potential kernel: Δa = 4 at 0 and 0 elsewhere, a(0) = 0, and a(x) = (2/π)(ln |x| + κ) + O(|x|⁻²).

**1. The picture at the scale of N.** Choose M with T(M) ≤ t < T(M + 1). By step 2 of the limit proof N/M → 1. By step 5, u(x)/M is close to V¹(x/√M), uniformly on every fixed ring ε ≤ |x|/√M ≤ 1/ε. As V¹ is continuous there, u(x)/N = V¹(x/√N) + o(1) on such rings.

**2. Cancel the source exactly.** Let

> F(x) = u(x)/N + a(x)/4 − (ln N)/4π − κ/2π.

Outside the source Δu is the number of grains, 0 to 7. As u is 0 far away, all values of Δu add up to 0, so Δu(0) = −N exactly. With Δa(0)/4 = 1 this gives ΔF(0) = 0, and so **0 ≤ ΔF ≤ 7/N everywhere, the source included**. On the rings of step 1 the logarithms cancel: F(x) = w(x/√N) + o(1).

**3. From the ring to the centre.** Take the ball of radius R = ε√N and its outer boundary. F has ΔF ≥ 0, so F(0) is at most its largest value on the boundary. F − 7|x|²/(4N) has a Laplacian of at most 0, since Δ|x|² = 4, so F(0) is at least the least value of F on the boundary, minus 7(R + 1)²/(4N). Let t → ∞ and then ε → 0. As w is continuous, both bounds tend to w(0), so F(0) → w(0).

**4.** F(0) = t/N − (ln N)/4π − κ/2π. Multiply by 4π. ∎

The point is to use the true number of grains N. An error of a constant factor times N/ln N in it would be multiplied by ln N and spoil the constant.

## What it says about the distance

Let N(n) be the number of grains when the sand reaches distance n, let L be the limit of N(n)/n², which exists by steps 6 and 7 of the limit proof, and C = L/2π. Then

> (a(n) − C n² ln n)/n² = (ln n/2π)·(N(n)/n² − L) + (L/4π)(ln L + B) + o(1).

So a(n) has a second term of the form D·n² exactly if (N(n)/n² − L)·ln n converges. That is open. Fits of C and D to pairs of rings up to 2,000 still drift.

[Back to the sandpile](README.md)
