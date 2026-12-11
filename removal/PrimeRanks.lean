import Mathlib.NumberTheory.FactorisationProperties
import Mathlib.Data.List.Prime
import Mathlib.NumberTheory.LucasPrimality
import Mathlib.Tactic.NormNum.Prime

/-!
# Which prime can be removed?

The statements are at the end. In four squarefree examples the primes
that work are exactly {3}, {the largest}, {5, 7, 11} and {5, 547}.
See `bad_choices` for triples and `no_two_ranks` for pairs.
Indices start at zero. All computations use kernel reduction.
-/
namespace Forced
open Finset

def makes (m e : ℕ) := ∃ s ⊆ m.divisors, ∑ d ∈ s, d = e

def mass (l : List ℕ) := (l.map (· + 1)).prod

/-- Upper bound on any attainable sum not exceeding the target. -/
def cap : List ℕ → ℕ → ℕ
  | [], e => if e = 0 then 0 else 1
  | p :: ps, e => min e (cap ps e + p * cap ps (e / p))

private lemma pos {l : List ℕ} (pr : ∀ p ∈ l, Nat.Prime p) : 0 < l.prod := by
  induction l with
  | nil => simp
  | cons p ps ih =>
    rw [List.prod_cons]
    exact Nat.mul_pos (pr p (by simp)).pos (ih fun q h => pr q (by simp [h]))

private lemma inList {p : ℕ} {l : List ℕ} (pr : ∀ r ∈ l, Nat.Prime r)
    (prime : Nat.Prime p) (h : p ∣ l.prod) : p ∈ l := by
  obtain ⟨a, ha, d⟩ := (Nat.prime_iff.mp prime).dvd_prod_iff.mp h
  rcases (Nat.dvd_prime (pr a ha)).mp d with one | eq
  · exact (prime.ne_one one).elim
  · exact eq.symm ▸ ha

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

private lemma headFacts {p : ℕ} {ps : List ℕ} (nd : (p::ps).Nodup)
    (pr : ∀ r ∈ p::ps, Nat.Prime r) :
    p.Prime ∧ ¬p ∣ ps.prod ∧ 0 < ps.prod := by
  have hp := pr p (by simp)
  have tail : ∀ r ∈ ps, Nat.Prime r := fun r h => pr r (List.mem_cons_of_mem _ h)
  exact ⟨hp,fun hd => (List.nodup_cons.mp nd).1 (inList tail hp hd), pos tail⟩

private lemma values {l : List ℕ} (nd : l.Nodup) (pr : ∀ p ∈ l, Nat.Prime p) :
    (∑ d ∈ l.prod.divisors, d) = mass l := by
  induction l with
  | nil => simp [mass]
  | cons p ps ih =>
    obtain ⟨hp,h,hm⟩ := headFacts nd pr
    obtain ⟨split,dis⟩ := pieces hp h hm
    have full := ih (List.nodup_cons.mp nd).2 (fun r h => pr r (List.mem_cons_of_mem _ h))
    rw [List.prod_cons,split,sum_union dis,sum_image (fun _ _ _ _ eq => Nat.mul_left_cancel hp.pos eq),
      ← mul_sum,full]
    simp [mass,add_mul,add_comm]

private lemma splitSum {p m e : ℕ} (hp : Nat.Prime p) (h : ¬p ∣ m) (hm : 0 < m)
    (he : makes (p*m) e) : ∃ a b, makes m a ∧ makes m b ∧ e = a + p*b := by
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

/- First try total usable weight. For a split e = A + q B, every A must equal
e mod q plus an integer multiple of q. A second split then bounds A mod r. -/
-- If only the first residue fits, the top divisor may be compulsory.
def missing (l : List ℕ) (r z : ℕ) : Bool :=
  decide (mass l < z + r ∧ mass l < z + l.prod ∧
         (z < l.prod ∨ cap l (z - l.prod) < z - l.prod))

def residue (q r : ℕ) (l : List ℕ) (e : ℕ) : Bool :=
  let t := e % q
  let u := (r+1)*mass l
  decide (u < t) || (List.range ((u-t)/q+1)).all (fun j => missing l r ((t+j*q)%r))

def blocked (l : List ℕ) (e : ℕ) : Bool :=
  decide (cap l e < e) || match l with
    | q :: r :: t => residue q r t e
    | _ => false

private lemma bound {l : List ℕ} (nd : l.Nodup) (pr : ∀ p ∈ l, Nat.Prime p)
    {e : ℕ} (he : makes l.prod e) : e ≤ mass l := by
  obtain ⟨s,sub,rfl⟩ := he
  exact (sum_le_sum_of_subset (f:=fun x => x) sub).trans_eq (values nd pr)

private lemma cut {l : List ℕ} (nd : l.Nodup) (pr : ∀ p ∈ l, Nat.Prime p)
    {e y : ℕ} (he : makes l.prod e) (hy : e ≤ y) : e ≤ cap l y := by
  induction l generalizing e y with
  | nil =>
    have h : e ≤ 1 := bound nd pr he
    rw [cap]
    split <;> omega
  | cons p ps ih =>
    obtain ⟨hp,h,hm⟩ := headFacts nd pr
    rw [List.prod_cons] at he
    obtain ⟨a,b,ha,hb,rfl⟩ := splitSum hp h hm he
    have hi : ∀ {u v : ℕ}, makes ps.prod u → u ≤ v → u ≤ cap ps v :=
      fun hh ll => ih (List.nodup_cons.mp nd).2 (fun r hr => pr r (List.mem_cons_of_mem _ hr)) hh ll
    rw [cap,le_min_iff]
    refine ⟨hy,Nat.add_le_add (hi ha (by omega)) (Nat.mul_le_mul_left p (hi hb ?_))⟩
    rw [Nat.le_div_iff_mul_le hp.pos,Nat.mul_comm]
    omega

private lemma noMiss {l : List ℕ} {r x : ℕ} (nd : l.Nodup) (pr : ∀ p ∈ l, Nat.Prime p)
    (hx : makes l.prod x) : missing l r (x%r) = false := by
  have b := bound nd pr hx
  unfold missing
  rw [decide_eq_false_iff_not]
  rintro ⟨hi,ht,bad⟩
  have eq : x % r = x := by
    by_cases hr : r = 0
    · simp [hr]
    · exact Nat.mod_eq_of_lt (by have := Nat.mod_lt x (Nat.pos_of_ne_zero hr)
                                 by_contra! h
                                 have hmul := Nat.mul_le_mul_left r ((Nat.le_div_iff_mul_le
                                   (Nat.pos_of_ne_zero hr)).mpr (show 1*r ≤ x by simpa using h))
                                 have := Nat.mod_add_div x r
                                 omega)
  rw [eq] at ht bad
  obtain ⟨s,sub,rfl⟩ := hx
  have used : l.prod ∈ s := by
    by_contra h
    have hsub : insert l.prod s ⊆ l.prod.divisors :=
      insert_subset (Nat.mem_divisors_self _ (pos pr).ne') sub
    have u := sum_le_sum_of_subset (f:=fun x => x) hsub
    rw [sum_insert h,values nd pr] at u
    omega
  have rest : makes l.prod ((∑ d ∈ s, d) - l.prod) := by
    refine ⟨s.erase l.prod, (erase_subset _ _).trans sub, ?_⟩
    have := sum_erase_add (f:=fun d => d) s used
    omega
  have small := cut nd pr rest le_rfl
  have := sum_erase_add (f:=fun d => d) s used
  omega

private lemma residueFalse {q r e a b x y : ℕ} {l : List ℕ} (hq : 0 < q)
    (ha : a ≤ (r+1)*mass l) (hx : missing l r (x%r) = false)
    (he : e = a + q*b) (h : a = x + r*y) :
    residue q r l e = false := by
  have ht : e % q = a % q := by rw [he,Nat.add_mul_mod_self_left]
  have lo := Nat.mod_le a q
  have hit : e % q + a/q*q = a := by rw [ht,Nat.mul_comm (a/q),Nat.mod_add_div]
  have mem : a/q ∈ List.range (((r+1)*mass l-e%q)/q+1) := by
    rw [List.mem_range,Nat.lt_succ_iff,Nat.le_div_iff_mul_le hq]
    omega
  unfold residue
  simp only [Bool.or_eq_false_iff,decide_eq_false_iff_not,List.all_eq_false]
  refine ⟨by omega, a/q,mem, ?_⟩
  rw [hit,h,Nat.add_mul_mod_self_left,hx]
  decide

theorem blocked_sound {l : List ℕ} {e : ℕ} (nd : l.Nodup) (pr : ∀ p ∈ l, Nat.Prime p)
    (h : blocked l e = true) : ¬ makes l.prod e := by
  intro he
  unfold blocked at h
  rcases Bool.or_eq_true_iff.mp h with small | phase
  · exact (not_lt_of_ge (cut nd pr he le_rfl)) (of_decide_eq_true small)
  · match l with
    | [] => contradiction
    | [_] => contradiction
    | q :: r :: t =>
      obtain ⟨hq,nq,hmt⟩ := headFacts nd pr
      have pr' : ∀ p ∈ r::t, Nat.Prime p := fun _ hp => pr _ (List.mem_cons_of_mem _ hp)
      have nd' := (List.nodup_cons.mp nd).2
      obtain ⟨hr,nr,ht⟩ := headFacts nd' pr'
      rw [List.prod_cons] at he
      obtain ⟨a,b,ha,_,eq⟩ := splitSum hq nq hmt he
      have ba := bound nd' pr' ha
      rw [List.prod_cons] at ha
      obtain ⟨x,y,hx,_,eq'⟩ := splitSum hr nr ht ha
      have bx := noMiss (r:=r) (List.nodup_cons.mp nd').2 (fun _ hp => pr' _ (List.mem_cons_of_mem _ hp)) hx
      change residue q r t e = true at phase
      rw [residueFalse hq.pos (by simpa [mass] using ba) bx eq eq'] at phase
      contradiction

def description (n e : ℕ) (good : List ℕ) : Prop :=
  Odd n ∧ Nat.Abundant n ∧ (∀ m ∈ n.properDivisors, m.Deficient) ∧
  (∑ d ∈ n.properDivisors, d) = n + e ∧
  ∀ p : ℕ, Nat.Prime p → p ∣ n → (makes (n/p) e ↔ p ∈ good)

private lemma lower {a b : ℕ} (ha : 0 < a) (hb : 0 < b) (div : a ∣ b)
    (small : (∑ d ∈ b.divisors, d) < 2*b) : a.Deficient := by
  have h := Nat.abundancyIndex_le_of_dvd hb.ne' div
  have h' : b.abundancyIndex < 2 := by
    rw [Nat.abundancyIndex, div_lt_iff₀ (by positivity)]
    exact_mod_cast small
  have hh := lt_of_le_of_lt h h'
  rw [Nat.abundancyIndex, div_lt_iff₀ (by positivity)] at hh
  have h'' : (∑ d ∈ a.divisors, d) < 2*a := by exact_mod_cast hh
  rw [Nat.sum_divisors_eq_sum_properDivisors_add_self] at h''
  unfold Nat.Deficient
  omega

def witness (n e : ℕ) (w : List ℕ) : Prop :=
  w.Nodup ∧ (∀ d ∈ w, d ∣ n) ∧ w.sum = e

instance (n e : ℕ) (w : List ℕ) : Decidable (witness n e w) := by
  unfold witness
  infer_instance

theorem certify {l good : List ℕ} {e : ℕ} (w : ℕ → List ℕ)
    (nd : l.Nodup) (pr : ∀ p ∈ l, Nat.Prime p)
    (odd : l.prod % 2 = 1) (he : 0 < e) (total : mass l = 2*l.prod+e)
    (strict : ∀ p ∈ l, mass (l.erase p) < 2*(l.erase p).prod)
    (miss : ∀ p ∈ l, p ∉ good → blocked (l.erase p) e = true)
    (hit : ∀ p ∈ good, witness (l.prod/p) e (w p)) :
    description l.prod e good := by
  have sum := (values nd pr).trans total
  have eq : ∀ p ∈ l, l.prod/p = (l.erase p).prod := by
    intro p hp
    exact (congrArg (· / p) (List.prod_erase hp)).symm.trans
      (Nat.mul_div_cancel_left _ (pr p hp).pos)
  have proper : (∑ d ∈ l.prod.properDivisors, d) = l.prod + e := by
    rw [Nat.sum_divisors_eq_sum_properDivisors_add_self] at sum
    omega
  refine ⟨Nat.odd_iff.mpr odd,by unfold Nat.Abundant; omega,?_,proper,?_⟩
  · intro m hm
    obtain ⟨⟨k,hk⟩,lt⟩ := Nat.mem_properDivisors.mp hm
    have hm0 := Nat.pos_of_mem_properDivisors hm
    obtain ⟨p,hp,div⟩ := Nat.exists_prime_and_dvd (show k ≠ 1 by
      intro h
      rw [h,mul_one] at hk
      omega)
    have mem := inList pr hp (show p ∣ l.prod by rw [hk]; exact dvd_mul_of_dvd_right div _)
    have prs : ∀ r ∈ l.erase p, Nat.Prime r := fun r h => pr _ (List.erase_subset h)
    have rel : m ∣ (l.erase p).prod := by
      rw [←eq p mem]
      apply Nat.dvd_div_of_mul_dvd
      rw [hk,Nat.mul_comm p]
      exact mul_dvd_mul_left _ div
    apply lower hm0 (pos prs) rel
    rw [(values (nd.erase p) prs)]
    exact strict p mem
  · intro p hp div
    have mem := inList pr hp div
    constructor
    · intro h
      by_contra notmem
      rw [eq p mem] at h
      exact blocked_sound (nd.erase p) (fun _ ha => pr _ (List.erase_subset ha)) (miss p mem notmem) h
    · intro goodp
      obtain ⟨nodup,sub,sw⟩ := hit p goodp
      have nonzero : l.prod/p ≠ 0 := by
        rw [eq p mem]
        exact (pos (fun _ h => pr _ (List.erase_subset h))).ne'
      refine ⟨(w p).toFinset,fun d hd => Nat.mem_divisors.mpr
        ⟨sub d (List.mem_toFinset.mp hd),nonzero⟩,?_⟩
      rw [List.sum_toFinset _ nodup]
      simpa using sw

-- Binary modular exponentiation. All exponents here fit in 67 bits.
private def mpow (n : ℕ) : ℕ → ℕ → ℕ → ℕ
  | 0, _, _ => 1 % n
  | k+1, a, e => (a ^ (e % 2) * mpow n k (a^2 % n) (e / 2)) % n

private theorem mpow_correct (n k a e : ℕ) (h : e < 2^k) :
    mpow n k a e = a^e % n := by
  induction k generalizing a e with
  | zero =>
    have : e = 0 := Nat.eq_zero_of_le_zero (Nat.le_of_lt_succ h)
    simp [mpow, this]
  | succ k ih =>
    have he : e / 2 < 2^k := (Nat.div_lt_iff_lt_mul (by decide)).mpr (by
      rwa [Nat.pow_succ] at h)
    rw [mpow, ih _ _ he, ← Nat.pow_mod, Nat.mul_mod_mod, ← pow_mul, ← pow_add,
      Nat.mod_add_div]

private theorem checked (n a : ℕ) (fs : List ℕ)
    (hf : ∀ p ∈ fs, Nat.Prime p) (hprod : fs.prod = n - 1)
    (hb : n - 1 < 2^67)
    (hfull : mpow n 67 a (n-1) = 1 % n)
    (hsub : ∀ q ∈ fs, mpow n 67 a ((n-1)/q) ≠ 1 % n) : n.Prime := by
  apply lucas_primality n (a : ZMod n)
  · rw [← Nat.cast_pow, ← Nat.cast_one (R := ZMod n), ZMod.natCast_eq_natCast_iff]
    rwa [mpow_correct _ _ _ _ hb] at hfull
  intro q hq hd
  have hmem : q ∈ fs := by
    rw [← hprod] at hd
    clear hprod hsub
    induction fs with
    | nil => exact (hq.ne_one (Nat.eq_one_of_dvd_one hd)).elim
    | cons x xs ih =>
      rw [List.prod_cons, hq.dvd_mul] at hd
      rcases List.forall_mem_cons.mp hf with ⟨hx, hxs⟩
      exact List.mem_cons.mpr (hd.imp (Nat.prime_dvd_prime_iff_eq hq hx).mp (ih hxs))
  specialize hsub q hmem
  rw [mpow_correct _ _ _ _ ((Nat.div_le_self _ _).trans_lt hb)] at hsub
  rwa [← Nat.cast_pow, ← Nat.cast_one (R := ZMod n), Ne, ZMod.natCast_eq_natCast_iff]

private lemma p1766179 : Nat.Prime 1766179 := by
  refine checked _ 2 [2, 3, 3, 3, 32707] ?_ rfl (by decide) (by decide +kernel) (by decide +kernel)
  simp only [List.forall_mem_cons]
  norm_num

private lemma p2539651 : Nat.Prime 2539651 := by
  refine checked _ 7 [2, 3, 5, 5, 16931] ?_ rfl (by decide) (by decide +kernel) (by decide +kernel)
  simp only [List.forall_mem_cons]
  norm_num

private lemma p3278917 : Nat.Prime 3278917 := by
  refine checked _ 2 [2, 2, 3, 3, 91081] ?_ rfl (by decide) (by decide +kernel) (by decide +kernel)
  simp only [List.forall_mem_cons]
  norm_num

private lemma p3940273 : Nat.Prime 3940273 := by
  refine checked _ 11 [2, 2, 2, 2, 3, 3, 3, 7, 1303] ?_ rfl (by decide) (by decide +kernel) (by decide +kernel)
  simp only [List.forall_mem_cons]
  norm_num

private lemma p15761093 : Nat.Prime 15761093 := by
  refine checked _ 2 [2, 2, 3940273] ?_ rfl (by decide) (by decide +kernel) (by decide +kernel)
  simp only [List.forall_mem_cons, p3940273]
  norm_num

private lemma p26321993 : Nat.Prime 26321993 := by
  refine checked _ 3 [2, 2, 2, 19, 157, 1103] ?_ rfl (by decide) (by decide +kernel) (by decide +kernel)
  simp only [List.forall_mem_cons]
  norm_num

private lemma p27151903 : Nat.Prime 27151903 := by
  refine checked _ 3 [2, 3, 3, 3, 211, 2383] ?_ rfl (by decide) (by decide +kernel) (by decide +kernel)
  simp only [List.forall_mem_cons]
  norm_num

private lemma p271991567 : Nat.Prime 271991567 := by
  refine checked _ 5 [2, 7, 11, 1766179] ?_ rfl (by decide) (by decide +kernel) (by decide +kernel)
  simp only [List.forall_mem_cons, p1766179]
  norm_num

private lemma p275429029 : Nat.Prime 275429029 := by
  refine checked _ 14 [2, 2, 3, 7, 3278917] ?_ rfl (by decide) (by decide +kernel) (by decide +kernel)
  simp only [List.forall_mem_cons, p3278917]
  norm_num

private lemma p1248987539 : Nat.Prime 1248987539 := by
  refine checked _ 2 [2, 23, 27151903] ?_ rfl (by decide) (by decide +kernel) (by decide +kernel)
  simp only [List.forall_mem_cons, p27151903]
  norm_num

private lemma p21088583161 : Nat.Prime 21088583161 := by
  refine checked _ 11 [2, 2, 2, 3, 5, 23, 109, 70099] ?_ rfl (by decide) (by decide +kernel) (by decide +kernel)
  simp only [List.forall_mem_cons]
  norm_num

private lemma p651971495359 : Nat.Prime 651971495359 := by
  refine checked _ 3 [2, 3, 3, 29, 1248987539] ?_ rfl (by decide) (by decide +kernel) (by decide +kernel)
  simp only [List.forall_mem_cons, p1248987539]
  norm_num

private lemma p20942930589983 : Nat.Prime 20942930589983 := by
  refine checked _ 5 [2, 379, 1753, 15761093] ?_ rfl (by decide) (by decide +kernel) (by decide +kernel)
  simp only [List.forall_mem_cons, p15761093]
  norm_num

private lemma p52193959043610959 : Nat.Prime 52193959043610959 := by
  refine checked _ 7 [2, 7, 3851, 36779, 26321993] ?_ rfl (by decide) (by decide +kernel) (by decide +kernel)
  simp only [List.forall_mem_cons, p26321993]
  norm_num

private lemma p5741335494797205491 : Nat.Prime 5741335494797205491 := by
  refine checked _ 6 [2, 5, 11, 52193959043610959] ?_ rfl (by decide) (by decide +kernel) (by decide +kernel)
  simp only [List.forall_mem_cons, p52193959043610959]
  norm_num

private lemma p106375469231561831867 : Nat.Prime 106375469231561831867 := by
  refine checked _ 2 [2, 2539651, 20942930589983] ?_ rfl (by decide) (by decide +kernel) (by decide +kernel)
  simp only [List.forall_mem_cons, p2539651, p20942930589983]
  norm_num

lemma primes8 : ∀ p ∈
    ([3, 5, 7, 11, 547, 1291, 275429029, 21088583161, 5741335494797205491] : List ℕ), Nat.Prime p := by
  simp only [List.forall_mem_cons, p275429029, p21088583161, p5741335494797205491]
  norm_num

lemma primes6 : ∀ p ∈
    ([3, 5, 7, 11, 547, 1291, 271991567, 651971495359, 106375469231561831867] : List ℕ), Nat.Prime p := by
  simp only [List.forall_mem_cons, p271991567, p651971495359, p106375469231561831867]
  norm_num

private lemma p265511 : Nat.Prime 265511 := by
  refine checked _ 14 [2, 5, 7, 3793] ?_ rfl (by decide) (by decide +kernel) (by decide +kernel)
  simp only [List.forall_mem_cons]
  norm_num

private lemma p3186133 : Nat.Prime 3186133 := by
  refine checked _ 2 [2, 2, 3, 265511] ?_ rfl (by decide) (by decide +kernel) (by decide +kernel)
  simp only [List.forall_mem_cons, p265511]
  norm_num

private lemma p5359741 : Nat.Prime 5359741 := by
  refine checked _ 6 [2, 2, 3, 5, 89329] ?_ rfl (by decide) (by decide +kernel) (by decide +kernel)
  simp only [List.forall_mem_cons]
  norm_num

private lemma p271893301 : Nat.Prime 271893301 := by
  refine checked _ 2 [2, 2, 3, 5, 5, 7, 43, 3011] ?_ rfl (by decide) (by decide +kernel) (by decide +kernel)
  simp only [List.forall_mem_cons]
  norm_num

private lemma p13547437517 : Nat.Prime 13547437517 := by
  refine checked _ 2 [2, 2, 1063, 3186133] ?_ rfl (by decide) (by decide +kernel) (by decide +kernel)
  simp only [List.forall_mem_cons, p3186133]
  norm_num

private lemma p4877077506121 : Nat.Prime 4877077506121 := by
  refine checked _ 11 [2, 2, 2, 3, 3, 5, 13547437517] ?_ rfl (by decide) (by decide +kernel) (by decide +kernel)
  simp only [List.forall_mem_cons, p13547437517]
  norm_num

private lemma p129153015641209697 : Nat.Prime 129153015641209697 := by
  refine checked _ 3 [2, 2, 2, 2, 2, 23, 4933, 6637, 5359741] ?_ rfl (by decide) (by decide +kernel) (by decide +kernel)
  simp only [List.forall_mem_cons, p5359741]
  norm_num

private lemma p10332241251296775761 : Nat.Prime 10332241251296775761 := by
  refine checked _ 3 [2, 2, 2, 2, 5, 129153015641209697] ?_ rfl (by decide) (by decide +kernel) (by decide +kernel)
  simp only [List.forall_mem_cons, p129153015641209697]
  norm_num

lemma primes7 : ∀ p ∈
    ([3, 5, 7, 11, 547, 1291, 271893301, 4877077506121, 10332241251296775761] : List ℕ), Nat.Prime p := by
  simp only [List.forall_mem_cons, p271893301, p4877077506121, p10332241251296775761]
  norm_num

private lemma p5664671 : Nat.Prime 5664671 := by
  refine checked _ 11 [2, 5, 11, 23, 2239] ?_ rfl (by decide) (by decide +kernel) (by decide +kernel)
  simp only [List.forall_mem_cons]
  norm_num

private lemma p19635079 : Nat.Prime 19635079 := by
  refine checked _ 6 [2, 3, 1217, 2689] ?_ rfl (by decide) (by decide +kernel) (by decide +kernel)
  simp only [List.forall_mem_cons]
  norm_num

private lemma p147281447 : Nat.Prime 147281447 := by
  refine checked _ 5 [2, 13, 5664671] ?_ rfl (by decide) (by decide +kernel) (by decide +kernel)
  simp only [List.forall_mem_cons, p5664671]
  norm_num

private lemma p353431423 : Nat.Prime 353431423 := by
  refine checked _ 3 [2, 3, 3, 19635079] ?_ rfl (by decide) (by decide +kernel) (by decide +kernel)
  simp only [List.forall_mem_cons, p19635079]
  norm_num

private lemma p1178251577 : Nat.Prime 1178251577 := by
  refine checked _ 3 [2, 2, 2, 147281447] ?_ rfl (by decide) (by decide +kernel) (by decide +kernel)
  simp only [List.forall_mem_cons, p147281447]
  norm_num

private lemma p1352160613 : Nat.Prime 1352160613 := by
  refine checked _ 2 [2, 2, 3, 3, 11, 19, 29, 6197] ?_ rfl (by decide) (by decide +kernel) (by decide +kernel)
  simp only [List.forall_mem_cons]
  norm_num

private lemma p638974561051285567 : Nat.Prime 638974561051285567 := by
  refine checked _ 5 [2, 3, 1931, 40787, 1352160613] ?_ rfl (by decide) (by decide +kernel) (by decide +kernel)
  simp only [List.forall_mem_cons, p1352160613]
  norm_num

lemma primes9 : ∀ p ∈
    ([3, 5, 7, 11, 547, 1291, 353431423, 1178251577, 638974561051285567] : List ℕ), Nat.Prime p := by
  simp only [List.forall_mem_cons, p353431423, p1178251577, p638974561051285567]
  norm_num

set_option maxRecDepth 8192
set_option maxHeartbeats 1600000

-- A mask is just compression. Every decoded list is separately checked
-- for divisibility, distinctness and its exact sum.
private def decode : List ℕ → ℕ → List ℕ
  | [], n => if n = 1 then [1] else []
  | p::l, n =>
    let k := 2 ^ (2 ^ l.length)
    decode l (n % k) ++ (decode l (n / k)).map (p * ·)

def row8 : List ℕ := [3, 5, 7, 11, 547, 1291, 275429029, 21088583161, 5741335494797205491]

private def hit8 : ℕ → List ℕ
  | 3 => decode (row8.erase 3) 0x5241425011504040000010140000000710015100000000011000004052405031
  | _ => []

theorem smallestOnly : description 27199792571142744470318960389054494907374949365
    4737537563479991525918332950 [3] := by
  refine certify (l:=row8.reverse) hit8 (by decide +kernel) ?_
    (by decide +kernel) (by decide +kernel) (by decide +kernel)
    (by decide +kernel) (by decide +kernel) (by decide +kernel)
  exact fun p h => primes8 p (List.mem_reverse.mp h)

def row9 : List ℕ := [3, 5, 7, 11, 547, 1291, 353431423, 1178251577, 638974561051285567]

private def hit9 : ℕ → List ℕ
  | 638974561051285567 => decode (row9.erase 638974561051285567) 0xff7fffffff5ef7ffdbfffff7ffffffe6ffef4fedf7feffbffffffffedffdfff1
  | _ => []

theorem largestOnly : description 217031269175231615841996507184903210280754795
    668292943873029502481056554 [638974561051285567] := by
  refine certify (l:=row9.reverse) hit9 (by decide +kernel) ?_
    (by decide +kernel) (by decide +kernel) (by decide +kernel)
    (by decide +kernel) (by decide +kernel) (by decide +kernel)
  exact fun p h => primes9 p (List.mem_reverse.mp h)

def row6 : List ℕ := [3, 5, 7, 11, 547, 1291, 271991567, 651971495359, 106375469231561831867]

private def hit6 : ℕ → List ℕ
  | 5 => decode (row6.erase 5) 0x244015003100113010040000300152241000413040002010501001016040020
  | 7 => decode (row6.erase 7) 0x4105110007100301050005400601042145000011001001050100000204000071
  | 11 => decode (row6.erase 11) 0x4305155301004010450400510300002145000501500101010000104604021035
  | _ => []

theorem middleThree : description 15385835656914781769088888678542636670933251065185
    144637064993079918109127734590 [5, 7, 11] := by
  refine certify (l:=row6.reverse) hit6 (by decide +kernel) ?_
    (by decide +kernel) (by decide +kernel) (by decide +kernel)
    (by decide +kernel) (by decide +kernel) (by decide +kernel)
  exact fun p h => primes6 p (List.mem_reverse.mp h)

def row7 : List ℕ := [3, 5, 7, 11, 547, 1291, 271893301, 4877077506121, 10332241251296775761]

private def hit7 : ℕ → List ℕ
  | 5 => decode (row7.erase 5) 0x4742437342435666454047535643457444430352524343424643435343531323
  | 547 => decode (row7.erase 547) 0x5141051104210421051405700421000344011405042341014421446744210404
  | _ => []

theorem fiveOr547 : description 11175018629227914188393997765640676888326389369735
    1081567721603999846840509819122 [5, 547] := by
  refine certify (l:=row7.reverse) hit7 (by decide +kernel) ?_
    (by decide +kernel) (by decide +kernel) (by decide +kernel)
    (by decide +kernel) (by decide +kernel) (by decide +kernel)
  exact fun p h => primes7 p (List.mem_reverse.mp h)

/-- The listed factors are the nine primes in increasing order, each used once.
The input itself is known to be semiperfect. -/
def admissible (l : List ℕ) : Prop := l.length = 9 ∧ l.Pairwise (· < ·) ∧
    (∀ p ∈ l, Nat.Prime p) ∧ Odd l.prod ∧ l.prod.Abundant ∧
    l.prod.Pseudoperfect ∧ ∀ m ∈ l.prod.properDivisors, m.Deficient

/-- Index zero denotes the smallest prime. -/
def worksAt (l : List ℕ) (i : Fin 9) : Prop :=
  makes (l.prod / l[i.val]!) ((∑ d ∈ l.prod.properDivisors, d) - l.prod)

private lemma complement {n p e : ℕ} (hn : 0 < n) (hp : Nat.Prime p) (div : p ∣ n)
    (sum : (∑ d ∈ n.properDivisors, d) = n+e) (he : makes (n/p) e) : n.Pseudoperfect := by
  obtain ⟨s,sub,hs⟩ := he
  have good : s ⊆ n.properDivisors := by
    intro d hd
    exact Nat.mem_properDivisors.mpr
      ⟨dvd_trans (Nat.dvd_of_mem_divisors (sub hd)) (Nat.div_dvd_of_dvd div),
       lt_of_le_of_lt (Nat.le_of_dvd (Nat.pos_of_ne_zero (Nat.mem_divisors.mp (sub hd)).2)
         (Nat.dvd_of_mem_divisors (sub hd))) (Nat.div_lt_self hn hp.one_lt)⟩
  refine ⟨hn,n.properDivisors \ s,sdiff_subset,?_⟩
  have := sum_sdiff good (f:=fun d => d)
  omega

private lemma reject {l : List ℕ} {e : ℕ} {good : List ℕ} {is : List (Fin 9)}
    (size : l.length = 9) (order : l.Pairwise (· < ·))
    (pr : ∀ p ∈ l, Nat.Prime p) (h : description l.prod e good)
    (one : ∃ a ∈ l, a ∈ good) (miss : ∀ i ∈ is, l[i.val]! ∉ good) :
    ∃ ps, admissible ps ∧ ∀ i ∈ is, ¬ worksAt ps i := by
  obtain ⟨odd,ab,strict,eq,test⟩ := h
  obtain ⟨p,mem,hit⟩ := one
  have yes := (test _ (pr _ mem) (List.dvd_prod mem)).mpr hit
  have semi := complement (pos pr) (pr _ mem) (List.dvd_prod mem) eq yes
  refine ⟨l,⟨size,order,pr,odd,ab,semi,strict⟩,?_⟩
  intro i hi
  have hk : i.val < l.length := by omega
  have hx : l[i.val]! ∈ l := by
    rw [getElem!_pos l i.val hk]
    exact List.getElem_mem hk
  unfold worksAt
  rw [eq, Nat.add_sub_cancel_left,test _ (pr _ hx) (List.dvd_prod hx)]
  exact miss i hi

/-- Unless the three positions include the first, second and last primes,
all three removals can fail on a single input. Repeated positions are allowed. -/
theorem bad_choices (i j k : Fin 9)
    (h : ¬ (0 ∈ [i,j,k] ∧ 1 ∈ [i,j,k] ∧ 8 ∈ [i,j,k])) :
    ∃ ps, admissible ps ∧ ∀ t ∈ [i,j,k], ¬ worksAt ps t := by
  have misses : ∀ a b c : Fin 9, ¬ (0 ∈ [a,b,c] ∧ 1 ∈ [a,b,c] ∧ 8 ∈ [a,b,c]) →
      (∀ t ∈ [a,b,c], row8[t.val]! ∉ [3]) ∨
      (∀ t ∈ [a,b,c], row9[t.val]! ∉ [638974561051285567]) ∨
      (∀ t ∈ [a,b,c], row6[t.val]! ∉ [5,7,11]) ∨
      (∀ t ∈ [a,b,c], row7[t.val]! ∉ [5,547]) := by decide +kernel
  rcases misses i j k h with a | b | c | d
  · exact reject (l:=row8) rfl (by decide +kernel) primes8 smallestOnly (by decide +kernel) a
  · exact reject (l:=row9) rfl (by decide +kernel) primes9 largestOnly (by decide +kernel) b
  · exact reject (l:=row6) rfl (by decide +kernel) primes6 middleThree (by decide +kernel) c
  · exact reject (l:=row7) rfl (by decide +kernel) primes7 fiveOr547 (by decide +kernel) d

/-- No choice of two fixed positions guarantees a successful removal. -/
theorem no_two_ranks (i j : Fin 9) :
    ∃ ps, admissible ps ∧ ¬ worksAt ps i ∧ ¬ worksAt ps j := by
  have h : ∀ a b : Fin 9, ¬ (0 ∈ [a,b,b] ∧ 1 ∈ [a,b,b] ∧ 8 ∈ [a,b,b]) := by decide +kernel
  obtain ⟨ps,ok,miss⟩ := bad_choices i j j (h i j)
  exact ⟨ps, ok, miss i (by simp), miss j (by simp)⟩

end Forced

#print axioms Forced.smallestOnly
#print axioms Forced.largestOnly
#print axioms Forced.middleThree
#print axioms Forced.fiveOr547
#print axioms Forced.bad_choices
#print axioms Forced.no_two_ranks
