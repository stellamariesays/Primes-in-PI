from fractions import Fraction


def P(n: int) -> int:
    return 120 * n * n + 151 * n + 47


def Q(n: int) -> int:
    return (2 * n + 1) * (4 * n + 3) * (8 * n + 1) * (8 * n + 5)


def v_q(x: Fraction, q: int) -> int:
    if x == 0:
        raise ValueError("Valuation of zero is infinite.")
    num, den = abs(x.numerator), x.denominator
    val = 0
    while num % q == 0:
        num //= q
        val += 1
    while den % q == 0:
        den //= q
        val -= 1
    return val


def y_n(n: int) -> Fraction:
    total = Fraction(0, 1)
    for k in range(n + 1):
        exp = n - k
        total += Fraction(4 * pow(16, exp, 8 * k + 1), 8 * k + 1)
        total -= Fraction(2 * pow(16, exp, 8 * k + 4), 8 * k + 4)
        total -= Fraction(pow(16, exp, 8 * k + 5), 8 * k + 5)
        total -= Fraction(pow(16, exp, 8 * k + 6), 8 * k + 6)
    return total - (total.numerator // total.denominator)


def main() -> None:
    resultants = {
        "2n+1": int(4 * Fraction(120 * (-1) ** 2, 4) + 2 * 151 * (-1) + 4 * 47),
        "4n+3": 120 * 9 - 151 * 12 + 47 * 16,
        "8n+1": 120 * 1 - 151 * 8 + 47 * 64,
        "8n+5": 120 * 25 - 151 * 40 + 47 * 64,
    }
    print("Resultants:", resultants)
    print(f"{'q':>4} {'n':>4} {'v_q(Delta_n)':>13} {'v_q(y_n)':>9} {'y_n (approx.)':>14}")
    for q in (17, 41, 73, 89):
        n = (q - 1) // 8
        delta = Fraction(P(n), Q(n))
        y = y_n(n)
        print(f"{q:>4} {n:>4} {v_q(delta, q):>13} {v_q(y, q):>9} {float(y):>14.6f}")


if __name__ == "__main__":
    main()
