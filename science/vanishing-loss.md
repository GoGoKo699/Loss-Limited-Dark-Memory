# The dark-memory capacity penalty as local loss vanishes

[Capacity theorem](capacity.md) · [Weighted kernel](weighted-kernel.md) · [Overlapping profiles in Multimode Dark Memory](https://github.com/GoGoKo699/Multimode-Dark-Memory/blob/main/science/overlapping-profiles.md)

Let $`B`$ be the number of emitters, $`r`$ the rank of the supplied collective profiles, and $`\epsilon=1-\eta`$ the homogeneous local excitation-loss probability. We use the [dark-input cell capacity](model.md#4-capacity-of-the-dark-input-architecture), with coding across independently repeated cells. The benchmark is $`BQ_{\mathrm{AD}}(\eta)`$, and all entropies and logarithms are in bits unless written as $`\ln`$.

## 1. Exact capacity of one uniform group

For one group of $`n`$ emitters with collective lowering $`J^-=\sum_{j=1}^n\sigma_j^-`$, put $`m=\lfloor n/2\rfloor`$. The $`k`$-excitation dark sector has projector $`P_k`$ and dimension

```math
d_k=\binom nk-\binom n{k-1},\qquad 0\le k\le m,
```

where $`\binom n{-1}=0`$. The spin-$`n/2-k`$ summand of the spin and permutation decomposition contributes one lowest-weight vector for each multiplicity copy. Those copies form the irreducible permutation representation of shape $`(n-k,k)`$. Thus the dark sectors carry distinct irreducible permutation representations.

For $`\eta\ge1/2`$, the restricted channel is degradable and coherent information is concave. Both the channel and its complement are permutation covariant. Averaging the input over permutations therefore preserves or improves its coherent information and gives $`\rho=\sum_k q_kP_k/d_k`$ for a probability law $`q`$ on $`0,\ldots,m`$. Both outputs stay dark and have the same symmetry. Given $`k`$ input excitations, the number of survivors after damping with survival $`t`$ has law $`\mathrm{Bin}(k,t)`$. Indeed, the sum of the Kraus effects for exactly $`k-j`$ losses is diagonal and is $`\binom kj t^j(1-t)^{k-j}`$ times the identity on the $`k`$-excitation space. The output block law is therefore

```math
(T_tq)_j=\sum_{k=j}^m\binom kj t^j(1-t)^{k-j}q_k .
```

Writing $`H`$ for the Shannon entropy, the exact finite group capacity is

```math
\begin{aligned}
Q_n(\eta)=\max_{q\in\mathcal P(\{0,\ldots,m\})}\biggl[&H(T_\eta q)-H(T_\epsilon q)\\
&+\sum_{j=0}^m\bigl((T_\eta q)_j-(T_\epsilon q)_j\bigr)\log_2 d_j\biggr].
\end{aligned}
```

It is zero for $`\eta\le1/2`$ and equals $`\log_2\binom n m`$ at $`\eta=1`$. For disjoint uniform groups, the common kernel and restricted channel factor across groups. Degradable-channel additivity makes the total capacity the sum of their exact group capacities.

## 2. Sharp asymptotics for the uniform group

Let $`p_*=p_\eta`$ maximize the [one-emitter coherent information](capacity.md#the-optimizer-lies-below-half-excitation), and write $`\delta=1-2p_*`$. As $`\epsilon\downarrow0`$,

```math
\delta\sim \tfrac12\epsilon\ln(1/\epsilon).
```

To see this, use $`p_*\to1/2`$ in the stationarity condition $`\eta\ln[(1-\eta p_*)/(\eta p_*)]=\epsilon\ln[(1-\epsilon p_*)/(\epsilon p_*)]`$. Its right-hand side is $`\epsilon\ln(1/\epsilon)+O(\epsilon)`$, and its left-hand side is asymptotic to $`2(1-2\eta p_*)`$. Since $`1-2\eta p_*=\delta+2\epsilon p_*`$, the stated equivalent follows.

Define the dark weight at the Bernoulli population $`p`$ by

```math
A_n(p)=\operatorname{Tr}(P_{\mathrm{dark}}\tau_p^{\otimes n})
=\mathbb E[a_n(K)],\qquad K\sim\mathrm{Bin}(n,p),
```

where $`a_n(k)=d_k/\binom nk=(n-2k+1)/(n-k+1)`$ for $`k\le m`$ and zero above $`m`$. With $`z=p/(1-p)`$, the binomial difference telescopes to

```math
A_n(p)=(1-z)\Pr(K\le m-1)+\Pr(K=m).
```

Uniformly as $`p\uparrow1/2`$ and $`n\to\infty`$, $`A_n(p)`$ is bounded above and below by positive constants times $`1-2p+n^{-1/2}`$. For the upper bound, use the maximal point probability at $`m`$, attained at $`p=m/n`$, which is $`O(n^{-1/2})`$ by Stirling's formula. For the lower bound, $`\Pr(K\le m-1)`$ is bounded below at $`p=1/2`$ and can only grow as $`p`$ decreases. When $`1-2p\le n^{-1/2}`$, the likelihood ratio at $`m`$ relative to $`p=1/2`$ is bounded below, so the central term supplies the $`n^{-1/2}`$ scale. Also, $`|A_n'(p)|=O(1)`$ uniformly. Adjacent values of $`a_n`$ differ by $`O(1/n)`$, and differentiation of a binomial expectation gives $`A_n'(p)=n\mathbb E[a_n(K'+1)-a_n(K')]`$ for $`K'\sim\mathrm{Bin}(n-1,p)`$.

**Upper bound on the group penalty.** In the [stationary relative-entropy bound](capacity.md#3-an-exact-coherent-information-identity), use the dark Gibbs input obtained by projecting $`\tau_{p_*}^{\otimes n}`$ onto the dark space and normalizing. This gives $`nQ_{\mathrm{AD}}(\eta)-Q_n(\eta)\le -\log_2 A_n(p_*)`$.

**Lower bound on the group penalty.** Let $`Y=T_\eta q`$, $`E=T_\epsilon q`$, $`R_Y=\mathrm{Bin}(n,\eta p_*)`$, $`R_E=\mathrm{Bin}(n,\epsilon p_*)`$, and $`g(k)=-\log_2 a_n(k)`$ on $`0,\ldots,m`$. The receiver and environment relative entropies from the stationary identity each split into a count divergence and an expected sector cost because the actual outputs are uniform on the dark sectors and the product references on the entire excitation sectors. Thus

```math
nQ_{\mathrm{AD}}(\eta)-I_c(q)
=D(Y\|R_Y)-D(E\|R_E)+\mathbb E_Yg-\mathbb E_Eg.
```

Independent thinning with retention $`s=\epsilon/\eta`$ maps $`Y,R_Y`$ to $`E,R_E`$. In fact $`D(E\|R_E)\le sD(Y\|R_Y)`$. To prove it, represent each count law on bit strings uniformly conditional on the count. The reference on strings is a Bernoulli product and the string divergence equals the count divergence. Reveal the independently sampled retained subset. By the KL chain rule against the product reference, the expected divergence of the retained coordinates is at most $`s`$ times the full divergence. For each coordinate, conditioning on the retained earlier coordinates can only reduce the expected conditional divergence compared with conditioning on every earlier coordinate. Discarding the subset identity and keeping the retained count gives the inequality by data processing.

The environment count is stochastically bounded by $`\mathrm{Bin}(m,\epsilon)`$. For $`k\le n/4`$, $`g(k)\le Ck/n`$, and on the whole dark range $`g(k)\le\log_2(n+1)`$. The probability of exceeding $`n/4`$ is exponentially small in $`n`$ for all sufficiently small $`\epsilon`$, by the binomial Chernoff bound. Hence $`\mathbb E_Eg=o(1)`$ uniformly in the joint limit. Since $`g\ge0`$, the variational formula for a Gibbs distribution gives

```math
D(Y\|R_Y)-D(E\|R_E)+\mathbb E_Yg
\ge(1-s)\bigl(D(Y\|R_Y)+\mathbb E_Yg\bigr)
\ge-(1-s)\log_2 A_n(\eta p_*).
```

The Lipschitz estimate gives $`|A_n(\eta p_*)-A_n(p_*)|=O(\epsilon)=o(A_n(p_*))`$, since $`\epsilon=o(\delta)`$. Moreover, $`s|\log_2 A_n(\eta p_*)|=o(1)`$ by the lower bound proportional to $`\delta`$. Both capacity bounds therefore give

```math
nQ_{\mathrm{AD}}(\eta)-Q_n(\eta)
=-\log_2 A_n(p_*)+o(1)
=\log_2\min\{\sqrt n,\delta^{-1}\}+O(1).
```

This holds along every joint limit $`\epsilon\downarrow0`$, $`n\to\infty`$.

### Gaussian crossover of the one-group penalty

Write $`t=\delta\sqrt n`$, with $`\Phi`$ and $`\phi`$ the standard normal distribution and density. Then

```math
A_n(p_*)=\frac{2}{\sqrt n}\bigl[t\Phi(t)+\phi(t)\bigr](1+o(1)).
```

For bounded $`t`$, on any subsequence with $`t\to t_0`$, the binomial central limit theorem gives $`(n-2K)/\sqrt n\Rightarrow\mathcal N(t_0,1)`$. The expression for $`a_n`$ and $`K/n\to1/2`$ identify the limit of $`\sqrt n A_n`$ as twice the expected positive part of that normal variable. The bounded second moments of $`(n-2K)/\sqrt n`$ give uniform integrability. If $`t\to\infty`$, Chebyshev's inequality in the telescoping formula gives $`\Pr(K\le m-1)\to1`$, and the central term is $`O(n^{-1/2})=o(\delta)`$. Then $`A_n\sim 1-z\sim2\delta`$, which agrees with the displayed formula. These two cases give the joint asymptotic without fixing a relation between $`n`$ and $`\epsilon`$.

## 3. The sharp leading coefficient over arbitrary profiles

Put $`b=B/r`$ and

```math
L=\log_2\min\{\sqrt b,\delta^{-1}\}.
```

For arbitrary complex rank-$`r`$ profiles, define $`\Delta_{\max}(B,r;\eta)`$ [as in the capacity theorem](capacity.md#5-a-matching-family-of-collective-modes). As $`\epsilon\downarrow0`$ and $`b\to\infty`$, the following two bounds hold with absolute error constants:

```math
rL-O(r)\ \le\ \Delta_{\max}(B,r;\eta)\ \le\ rL+\tfrac r2\log_2L+O(r).
```

Thus $`\Delta_{\max}/(rL)\to1`$. The two leading scales inside $`rL`$ are $`\tfrac r2\log_2(B/r)`$ and $`r\log_2[1/(\epsilon\ln(1/\epsilon))]`$, with their minimum setting the penalty up to lower-order terms. The corresponding rate penalty per emitter has leading term $`rL/B`$.

**Lower bound.** Partition the emitters into $`r`$ groups of nearly equal sizes, using one disjoint uniform profile per group. Their sizes are $`b+O(1)`$. Additivity and the one-group result give a total deficit $`rL+O(r)`$.

**Upper bound.** A small population tilt regularizes the [weighted kernel bound](weighted-kernel.md#1-weighted-common-kernel-theorem) at half excitation. For large $`L`$, set

```math
u=b^{-1/2}/\sqrt L,\qquad p_0=p_*-u.
```

Let $`\rho_0`$ be the dark Gibbs state at $`p_0`$, let $`\mu`$ be its mean excitation, and set $`D_0=D(\rho_0\|\tau_{p_0}^{\otimes B})`$. The weighted kernel bound gives

```math
D_0\le r\log_2\frac{1-p_0}{1-2p_0}
\le r\bigl[L+\tfrac12\log_2 L+O(1)\bigr].
```

Here $`1-2p_0=\delta+2u`$ is at least $`\max\{\delta,b^{-1/2}\}/\sqrt L`$. The product-reference divergence is at least the sum of marginal divergences. Measuring the local excitation and applying binary convexity and Pinsker's inequality gives $`|\mu-Bp_0|\le C\sqrt{BD_0}`$. The exact change of product reference is

```math
\begin{aligned}
D(\rho_0\|\tau_{p_*}^{\otimes B})
&=D_0+BD(\tau_{p_0}\|\tau_{p_*})\\
&\quad+(\mu-Bp_0)\log_2\frac{p_0(1-p_*)}{p_*(1-p_0)}.
\end{aligned}
```

Because $`p_0,p_*\to1/2`$, the last two terms are bounded above by $`C(Bu^2+u\sqrt{BD_0})=O(r)`$. Applying the stationary relative-entropy bound at $`p_*`$ to this same input gives the universal upper bound on the deficit.

## 4. Overlap can increase the penalty at the same width, rank and loss

### Four emitters and two profiles

Take rows $`(1,1,1,1)`$ and $`(1,2,3,4)`$. In the graded polynomial ring with $`x_i^2=0`$, raising operators act by multiplication. The dimension of each common dark sector is the dimension of the corresponding quotient sector after imposing the two raising forms. Their relations give $`x_2=-2x_3-3x_4`$ and $`x_1=x_3+2x_4`$. Then $`x_1^2=0`$ forces $`x_3x_4=0`$. The kernel consists of vacuum and a two-dimensional single-excitation space.

Homogeneous damping maps each single excitation to the same vector with amplitude $`\sqrt\eta`$ on the receiver and $`\sqrt\epsilon`$ on the environment. The other register is vacuum in each term. Averaging over unitaries on the two-dimensional excited space gives an input with vacuum weight $`1-p`$ and equal excited weights $`p/2`$. Its capacity for $`\eta\ge1/2`$ is

```math
Q_{\mathrm{overlap}}(4,\eta)
=\max_{0\le p\le1}\{f_\eta(p)+(2\eta-1)p\}.
```

This is the equal-decay case of the double-decay qutrit formula of [Chessa and Giovannetti, *Communications Physics* 4, 22 (2021), §III C, Eq. (60)](https://doi.org/10.1038/s42005-021-00524-4).

Two disjoint pairs have capacity $`2Q_{\mathrm{AD}}(\eta)`$. To compare, realize the twirled qutrit input as the two-logical-qubit distribution $`(1-p,p/2,p/2,0)`$ on vacuum, the two single-excitation states and the doubly excited state. With $`p>0`$, the receiver outputs have positive mutual information because their two excitation marginals are positive and the joint excitation is forbidden. A thinning with probability $`s=\epsilon/\eta`$ on one side alone contracts the mutual information to at most $`s`$ times its original value. To see this, retain the independent coin determining whether that side's bit is passed through or replaced by zero, take conditional mutual information, and discard the coin by data processing. Further thinning on the other side can only decrease mutual information. The [coherent-information additivity identity](capacity.md#1-the-independent-loss-benchmark) then gives strictly less than $`2Q_{\mathrm{AD}}(\eta)`$ for $`1/2<\eta\le1`$ and $`p>0`$. The vacuum input also has strictly smaller coherent information. The overlap thus beats the balanced $`2+2`$ arrangement at every positive-capacity survival. The $`1+3`$ disjoint arrangement has the same qutrit capacity as the overlap.

### Growing groups and every disjoint uniform arrangement

[Multimode Dark Memory](https://github.com/GoGoKo699/Multimode-Dark-Memory/blob/main/science/overlapping-profiles.md) compares two genuinely overlapping profiles across three groups of $`n`$ emitters with all rank-two disjoint uniform arrangements on the same $`B=3n`$ emitters. The ratio of the overlap dark dimension to the smallest disjoint dark dimension tends to $`\sqrt3/2`$.

To transfer the comparison to equal positive local loss, let $`d_G=\dim\mathcal K_G`$ and choose $`\rho=P_G/d_G`$. The output is bounded above as an operator by $`\mathcal A_\eta^{\otimes B}(I)/d_G`$, whose largest eigenvalue is $`(1+\epsilon)^B/d_G`$. Its entropy is at least $`\log_2d_G-B\log_2(1+\epsilon)`$. The environment entropy is at most the sum of the single-site entropies, each bounded by $`h_2(\epsilon)`$ for $`\epsilon\le1/2`$ because its excited-state population is at most $`\epsilon`$. The dark channel has input dimension $`d_G`$, so

```math
0\le\log_2d_G-Q_{\mathrm{dark}}(G,\eta)
\le B[\log_2(1+\epsilon)+h_2(\epsilon)]\le2B h_2(\epsilon).
```

This estimate holds uniformly over the profiles. Taking, for example, $`\epsilon=B^{-3}`$ shows that at the same positive local loss, the overlap incurs $`\log_2(2/\sqrt3)+o(1)`$ more deficit than the largest deficit among disjoint uniform arrangements. The independent-loss benchmark cancels in this comparison. The excess is smaller than the leading scale in §3.

At $`B=9`$ and $`r=2`$, the overlapping example has dark dimension $`56`$, while the smallest disjoint uniform dark dimension is $`60`$. At the common survival $`\eta=0.9999`$, the same entropy bound certifies at least $`\log_2(60/56)-18h_2(10^{-4})>0.073`$ extra qubits of capacity deficit for the overlap.
