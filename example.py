"""Simple Python example: list prime numbers up to a limit."""

from __future__ import annotations


def is_prime(n: int) -> bool:
    """Return True if n is prime."""
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False

    divisor = 3
    while divisor * divisor <= n:
        if n % divisor == 0:
            return False
        divisor += 2
    return True


def primes_up_to(limit: int) -> list[int]:
    """Return all prime numbers from 2 through limit."""
    return [number for number in range(2, limit + 1) if is_prime(number)]


def main() -> None:
    limit = 586
    primes = primes_up_to(limit)
    print(f"Prime numbers up to {limit}:")
    print(", ".join(str(prime) for prime in primes))


if __name__ == "__main__":
    main()
