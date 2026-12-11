"""Boundary inequalities. All decimal inputs below are exact rationals."""
from fractions import Fraction as F


def below(fixed, square, cap):
    """Assert fixed + sqrt(square) < cap."""
    assert fixed < cap and 0 <= square < (cap - fixed) ** 2


def mass():
    c = F("3.15")
    e = F(1, 16)
    assert 5 / (1 - e) < F("2.31") ** 2
    below(F("2.31"), c**2 / (300 * e), c)
    below(8 / (3 * (1 - e)), c**2 / (1800 * e), c)
    e = F(".05")
    assert F(".95") ** 2 / 4 > F(".225")
    assert F(".5") + F(".06") / (1 - e) < F(".565")
    z = F(1, 5)
    assert c**2 / (300 * F(".225")) < F(".384") ** 2
    assert (1 - 2 * z) / F(".225") > F(".384")
    assert (1 - z) * (z / F(".225") + F(".384")) < 1 / (1 - e)
    bound = F(".565") + 1 / (3 * (1 - e))
    assert bound < F(".925")
    below(F(".565") + F(1, 4), c**2 / 1200, F(".925"))
    extra = 1 / (3 * (1 - e) + 1) - 1 / (1 - e)
    assert 0 < extra**2 < c**2 / 15
    below(bound + extra / 3, c**2 / 135, F(".925"))
    below(F(".70"), c**2 / 360, F(".925"))
    below(F(".78"), c**2 / 600, F(".925"))
    assert F(".925") + F(1, 598) < F(".928")
    print("Both ordered-list bounds and charges passed")


def short_blocks():
    for rho, target in [(F(1, 2), F(".15")), (F(".70"), F(1, 2))]:
        assert rho - 1 + 2 * rho / F("1.502") > target
        assert rho - F(1, 2) + rho * F(299, 600) > target
    mu = F(".78")
    assert mu - 1 + 2 * mu / F("2.002") > F(1, 2)
    assert mu - F(1, 2) + mu * F(299, 900) > F(1, 2)
    assert F(".30") * (2 / F(".70")) ** 2 > F("2.4")
    print("Pair and triple bounds passed")


def gaps():
    k = F(648, 1365)
    assert 1 - 2 * k < F(".051") and 2 * k > F(".94")
    assert 3 * F(672, 1365) - 1 - k == F(3, 1365)
    assert F(2688, 1365) / F(".051") > 38
    assert F(".94") ** 2 * 315 > 260 and F("1.5") / 260 < F(".006")
    assert F(".94") * 38 / F(".477") > 72
    assert 3 * F(".473") - F(".75") * F(".477") / (260 * 38) > F("1.41")
    assert F("1.41") + F(1, 72) < F("1.43")
    assert 14 * 15 < 72 * 3
    x = 38 * 315
    low = F(".94") * x
    assert F(1 + 15 + 15**2) * x < F(".005") * low**13
    assert F(".946") > F(".027") * 35
    fee = F("1.01") * (F(".005") + F(".027") * (1 + F(1, 35)) / F(".94"))
    assert fee < F(".035") and F(".035") / (1 - F(".928") / 150) < F(".036")
    below(1 + F(1, 598), F("3.15") ** 2 / 72, F("1.41"))
    assert 2 * F("1.43") / 150 * x / (low - 1) < F(".021")
    assert F(2 * 1365, 2688) < F("1.016")
    assert F(".057") * F("1.016") + F(4 * 315 * x) / low**15 < F(".1")
    assert 3 * (F(".45") - 1 / low**15) - F(".928") > F(".4")
    assert F(".946") - F(".206") / 315 > F(".945")
    count = 3 * F(".94") * F(".945") * 2**30
    assert count == F("2861414586.7776") and int(count) + 4 == 2861414590
    print("Loss bounds and prime count passed")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    mass()
    short_blocks()
    gaps()
