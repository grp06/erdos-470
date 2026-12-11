import FormalConjectures.ErdosProblems.«470»

/-!
# A sufficient prime-pair condition for Erdős 470(ii)

Only the definitions are needed from the problem file. The final theorem takes
a prime-pair existence hypothesis. No analytic existence claim is made here.
-/

namespace WeirdGeometry
open Finset

/-- Sum of the divisors of the binary part. -/
def S (k : ℕ) : ℕ := 2^(k+1) - 1

/-- The excess equation is written additively to avoid truncated subtraction. -/
def GoodPair (k p q : ℕ) : Prop :=
  p.Prime ∧ q.Prime ∧ 2 < p ∧ S k < p ∧ p < q ∧
    ∃ e j : ℕ, S k * (1 + p + q) = p*q + e ∧
      e < p*q ∧ q*j + S k < e ∧ e < p*(j+1)

/-- The analytic input, stated separately from the elementary implication. -/
def PrimePairHypothesis : Prop := ∀ᶠ k in Filter.atTop, ∃ p q, GoodPair k p q

private lemma S_succ (k : ℕ) : S k + 1 = 2 * 2^k := by
  unfold S
  rw [Nat.sub_add_cancel (show 0 < (2:ℕ)^(k+1) by positivity), pow_succ, mul_comm]

private lemma sum_binary (k : ℕ) : (∑ d ∈ (2^k : ℕ).divisors, d) = S k := by
  rw [Nat.sum_divisors_prime_pow Nat.prime_two, Nat.geomSum_eq (by decide : 2 ≤ 2)]
  simp [S]

private lemma sum_prime {p : ℕ} (hp : p.Prime) : (∑ d ∈ p.divisors, d) = 1 + p := by
  rw [hp.divisors, sum_insert (by simpa using hp.ne_one.symm), sum_singleton]

private lemma sum_one {p : ℕ} (k : ℕ) (hp : p.Prime) (hp2 : 2 < p) :
    (∑ d ∈ (p * 2^k).divisors, d) = (1+p) * S k := by
  have h : p.Coprime 2 := hp.coprime_iff_not_dvd.mpr (Nat.not_dvd_of_pos_of_lt (by decide) hp2)
  rw [(h.pow_right k).sum_divisors_mul, sum_prime hp, sum_binary]

private lemma sum_two {p q : ℕ} (k : ℕ) (hp : p.Prime) (hq : q.Prime)
    (hp2 : 2 < p) (hpq : p < q) :
    (∑ d ∈ (q * (p * 2^k)).divisors, d) + p*q =
      2 * (q * (p * 2^k)) + S k * (1+p+q) := by
  have h : q.Coprime 2 := hq.coprime_iff_not_dvd.mpr
    (Nat.not_dvd_of_pos_of_lt (by decide) (hp2.trans hpq))
  have h' : q.Coprime p := hq.coprime_iff_not_dvd.mpr (Nat.not_dvd_of_pos_of_lt hp.pos hpq)
  rw [(h'.mul_right (h.pow_right k)).sum_divisors_mul, sum_prime hq, sum_one k hp hp2]
  have eq := congrArg (fun z : ℕ => p*q*z) (S_succ k)
  linarith only [eq]

/-- A sum of distinct divisors, allowing the number itself as a term. -/
private def Makes (m e : ℕ) : Prop := ∃ s ⊆ m.divisors, ∑ d ∈ s, d = e

-- The two disjoint classes of divisors, adapted from PrimeRanks.lean.
private lemma pieces {p m : ℕ} (hp : Nat.Prime p) (h : ¬ p ∣ m) (hm : 0 < m) :
    (p*m).divisors = m.divisors ∪ m.divisors.image (p * ·) ∧
    Disjoint m.divisors (m.divisors.image (p * ·)) := by
  constructor
  · ext d
    rw [mem_union, mem_image, Nat.mem_divisors, and_iff_left (Nat.mul_pos hp.pos hm).ne']
    constructor
    · intro hm'
      by_cases hd : p ∣ d
      · obtain ⟨b,rfl⟩ := hd
        exact Or.inr ⟨b, Nat.mem_divisors.mpr ⟨Nat.dvd_of_mul_dvd_mul_left hp.pos hm', hm.ne'⟩, rfl⟩
      · exact Or.inl (Nat.mem_divisors.mpr
          ⟨(hp.coprime_iff_not_dvd.mpr hd).symm.dvd_of_dvd_mul_left hm',hm.ne'⟩)
    · rintro (hd | ⟨b,hb,rfl⟩)
      · exact dvd_mul_of_dvd_right (Nat.dvd_of_mem_divisors hd) _
      · exact mul_dvd_mul_left p (Nat.dvd_of_mem_divisors hb)
  · rw [disjoint_left]
    intro d hd hd'
    obtain ⟨b,_,rfl⟩ := mem_image.mp hd'
    exact h (dvd_trans (dvd_mul_right p b) (Nat.dvd_of_mem_divisors hd))

private lemma splitSum {p m e : ℕ} (hp : Nat.Prime p) (h : ¬p ∣ m) (hm : 0 < m)
    (he : Makes (p*m) e) : ∃ a b, Makes m a ∧ Makes m b ∧ e = a + p*b := by
  obtain ⟨s,sub,rfl⟩ := he
  obtain ⟨split,dis⟩ := pieces hp h hm
  rw [split] at sub
  let u := m.divisors.filter (· ∈ s)
  let v := m.divisors.filter (fun d => p*d ∈ s)
  refine ⟨∑ d ∈ u, d,∑ d ∈ v, d,⟨u,filter_subset _ _,rfl⟩,⟨v,filter_subset _ _,rfl⟩,?_⟩
  have eq : (m.divisors ∪ m.divisors.image (p * ·)).filter (· ∈ s) = s := by
    ext x
    exact mem_filter.trans (and_iff_right_of_imp fun hx => sub hx)
  calc
    _ = ∑ d ∈ (m.divisors ∪ m.divisors.image (p * ·)).filter (· ∈ s), d := by rw [eq]
    _ = _ := by
      rw [filter_union,sum_union (dis.mono (filter_subset _ _) (filter_subset _ _)),filter_image,
          sum_image (fun _ _ _ _ heq => Nat.mul_left_cancel hp.pos heq),← mul_sum]

/-- A pseudoperfect representation leaves a complementary sum equal to the excess. -/
private lemma complement {n e : ℕ} (h : (∑ d ∈ n.divisors, d) = 2*n + e)
    (hn : n.Pseudoperfect) : Makes n e := by
  obtain ⟨_, t, ht, hsum⟩ := hn
  refine ⟨n.properDivisors \ t, sdiff_subset.trans Nat.properDivisors_subset_divisors, ?_⟩
  rw [Nat.sum_divisors_eq_sum_properDivisors_add_self] at h
  have he := sum_sdiff ht (f := fun d => d)
  omega

/-- The omitted divisors have total a + p*b + q*c + p*q*d. Below p*q the
last group is empty, and b+c puts the total on one side of the gap. -/
private lemma gap {k p q e j : ℕ} (hp : p.Prime) (hq : q.Prime)
    (hp2 : 2 < p) (hpq : p < q) (he : e < p*q)
    (hl : q*j + S k < e) (hu : e < p*(j+1)) :
    ¬ Makes (q * (p * 2^k)) e := by
  have hn : ¬p ∣ 2^k := fun h =>
    Nat.not_dvd_of_pos_of_lt (by decide) hp2 (hp.dvd_of_dvd_pow h)
  have hn' : ¬q ∣ p * 2^k := by
    rw [hq.dvd_mul]
    exact not_or.mpr ⟨Nat.not_dvd_of_pos_of_lt hp.pos hpq,
      fun h => Nat.not_dvd_of_pos_of_lt (by decide) (hp2.trans hpq) (hq.dvd_of_dvd_pow h)⟩
  intro h
  obtain ⟨x,y,hx,hy,hxy⟩ := splitSum hq hn' (Nat.mul_pos hp.pos (by positivity)) h
  obtain ⟨a,b,ha,_,hxa⟩ := splitSum hp hn (by positivity) hx
  obtain ⟨c,d,_,_,hyc⟩ := splitSum hp hn (by positivity) hy
  have ha' : a ≤ S k := by
    obtain ⟨t,ht,rfl⟩ := ha
    rw [← sum_binary]
    exact sum_le_sum_of_subset ht
  have hd : d = 0 := by
    by_contra hd
    have hpd : p ≤ p*d := Nat.le_mul_of_pos_right p (Nat.pos_of_ne_zero hd)
    have hpy : p ≤ y := by omega
    have hqe := Nat.mul_le_mul_left q hpy
    rw [mul_comm q p] at hqe
    omega
  rw [hd, mul_zero, add_zero] at hyc
  rw [hxa,hyc] at hxy
  rcases le_or_gt (b+c) j with hbc | hbc
  · have hb := Nat.mul_le_mul_right b hpq.le
    have hj := Nat.mul_le_mul_left q hbc
    rw [mul_add] at hj
    omega
  · have hc := Nat.mul_le_mul_right c hpq.le
    have hj := Nat.mul_le_mul_left p (show j+1 ≤ b+c from hbc)
    rw [mul_add p b] at hj
    omega

private lemma not_abundant_one {k p : ℕ} (hp : p.Prime) (hp2 : 2 < p)
    (hpk : S k < p) : ¬ (p * 2^k).Abundant := by
  rw [Nat.abundant_iff_sum_divisors, sum_one k hp hp2]
  have eq := congrArg (fun z : ℕ => p*z) (S_succ k)
  linarith only [hpk,eq]

/-- Omitting either prime leaves a non-abundant multiple of the divisor.
Keeping both primes forces a lower binary exponent, at which the excess
has already disappeared. -/
private lemma proper {k p q e : ℕ} (hp : p.Prime) (hq : q.Prime)
    (hp2 : 2 < p) (hpk : S k < p) (hpq : p < q)
    (heq : S k * (1+p+q) = p*q + e) (he : e < p*q) :
    ∀ d ∈ (q * (p * 2^k)).properDivisors, ¬ d.Abundant := by
  intro d hd ha
  obtain ⟨hdv,hlt⟩ := Nat.mem_properDivisors.mp hd
  by_cases hqd : q ∣ d
  case neg =>
    have hv := (hq.coprime_iff_not_dvd.mpr hqd).symm.dvd_of_dvd_mul_left hdv
    exact not_abundant_one hp hp2 hpk (ha.of_dvd hv (by have := hp.pos; positivity))
  by_cases hpd : p ∣ d
  case neg =>
    rw [mul_left_comm] at hdv
    have hv := (hp.coprime_iff_not_dvd.mpr hpd).symm.dvd_of_dvd_mul_left hdv
    exact not_abundant_one hq (hp2.trans hpq) (hpk.trans hpq)
      (ha.of_dvd hv (by have := hq.pos; positivity))
  have hcop : q.Coprime p := hq.coprime_iff_not_dvd.mpr (Nat.not_dvd_of_pos_of_lt hp.pos hpq)
  obtain ⟨t,rfl⟩ := hcop.mul_dvd_of_dvd_of_dvd hqd hpd
  rw [mul_assoc] at hdv hlt ha
  have ht := Nat.dvd_of_mul_dvd_mul_left hp.pos (Nat.dvd_of_mul_dvd_mul_left hq.pos hdv)
  obtain ⟨r,hr,rfl⟩ := (Nat.dvd_prime_pow Nat.prime_two).mp ht
  have hr' : r < k := lt_of_le_of_ne hr (by intro h; subst r; exact lt_irrefl _ hlt)
  have hs : 2 * S r ≤ S k := by
    have hb := Nat.pow_le_pow_right (by decide : 0 < 2) (show r+1 ≤ k from hr')
    unfold S
    rw [pow_succ 2 k]
    omega
  have hsm := Nat.mul_le_mul_right (1+p+q) hs
  rw [mul_assoc] at hsm
  have ha' := Nat.abundant_iff_sum_divisors.mp ha
  have hf := sum_two r hp hq hp2 hpq
  omega

/-- A certificate at one exponent gives a primitive weird number. -/
theorem primitive_of_goodPair {k p q : ℕ} (h : GoodPair k p q) :
    Erdos470.PrimitiveWeird (2^k * p * q) := by
  obtain ⟨hp,hq,hp2,hpk,hpq,e,j,heq,he,hl,hu⟩ := h
  rw [show 2^k * p * q = q * (p * 2^k) by ring]
  have hs : (∑ d ∈ (q * (p * 2^k)).divisors, d) = 2 * (q * (p * 2^k)) + e := by
    have hsum := sum_two k hp hq hp2 hpq
    omega
  refine ⟨⟨Nat.abundant_iff_sum_divisors.mpr (by omega), ?_⟩, ?_⟩
  · exact fun hps => gap hp hq hp2 hpq he hl hu (complement hs hps)
  · exact fun d hd hw => proper hp hq hp2 hpk hpq heq he d hd hw.1

/-- Arbitrarily large admissible exponents suffice. -/
theorem infinite_of_unbounded (h : ∀ b : ℕ, ∃ k ≥ b, ∃ p q, GoodPair k p q) :
    Set.Infinite Erdos470.PrimitiveWeird := by
  apply Set.infinite_of_forall_exists_gt
  intro b
  obtain ⟨k,hk,p,q,hpair⟩ := h b
  refine ⟨2^k * p * q, primitive_of_goodPair hpair, ?_⟩
  exact (hk.trans_lt (Nat.lt_two_pow_self)).trans_le
    ((Nat.le_mul_of_pos_right _ hpair.1.pos).trans (Nat.le_mul_of_pos_right _ hpair.2.1.pos))

/-- The conditional conclusion has exactly the type in the pinned problem. -/
theorem erdos_470_ii (h : PrimePairHypothesis) :
    Set.Infinite Erdos470.PrimitiveWeird := by
  obtain ⟨K,hK⟩ := Filter.eventually_atTop.mp h
  exact infinite_of_unbounded fun b => ⟨max b K, le_max_left _ _, hK _ (le_max_right _ _)⟩

end WeirdGeometry


#print axioms WeirdGeometry.primitive_of_goodPair
#print axioms WeirdGeometry.infinite_of_unbounded
#print axioms WeirdGeometry.erdos_470_ii
