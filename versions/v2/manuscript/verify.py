#!/usr/bin/env python3
from fractions import Fraction
from itertools import accumulate
from math import prod
from pathlib import Path
import argparse


def prefixes(factors):
    return list(accumulate(factors, lambda left, right: left * right, initial=1))


def check(condition, context):
    if not condition:
        raise ValueError(context)


def compare(path, term):
    seen = []
    for line in path.read_text(encoding='utf-8').splitlines():
        line = line.split('#', 1)[0].strip()
        if not line:
            continue
        index, expected = map(int, line.split())
        if 0 <= index <= 500:
            check(term(index) == expected, (path.name, index))
            seen.append(index)
    check(seen and seen == list(range(len(seen))), (path.name, 'index range'))
    print(f'{path.name}: {len(seen)} exact terms agree (n=0..{seen[-1]}).')


def shifted_prefix(row, length):
    return prod(row // divisor - 1 for divisor in range(1, length + 1))


def diagonal(index):
    return sum(shifted_prefix(index + 1 - length, length)
               for length in range((index + 1) // 3 + 1))


def ceiling_factors(index):
    return ((index + divisor - 1) // divisor for divisor in range(1, index + 1))


def main():
    parser = argparse.ArgumentParser()
    for option in ('ordinary', 'weighted', 'shifted', 'diagonal', 'even-border', 'odd-border'):
        parser.add_argument('--' + option, type=Path)
    args = parser.parse_args()

    for index in range(1, 501):
        factors = prefixes(index // divisor for divisor in range(1, index + 1))
        full = factors[-1]
        half, third = index // 2, index // 3
        weight = 2 ** (half - third)
        discrepancy = (index - half + 2) * full - sum(factors)
        check(0 < discrepancy and discrepancy * weight <= full, ('plateau', index))

    for index in range(1, 151):
        product = prod(index // divisor for divisor in range(1, index + 1))
        layer = prod(Fraction(level, level - 1) ** (index // level)
                     for level in range(2, index + 1))
        check(product == layer, ('ordinary product layers', index))
        shifted = prod(index // divisor - 1 for divisor in range(1, index // 2 + 1))
        shifted_layer = prod(Fraction(level, level - 1) ** (index // (level + 1))
                             for level in range(2, index))
        check(shifted == shifted_layer, ('shifted product layers', index))
        for length in range(index // 2 + 1):
            prefix_layer = prod(Fraction(level, level - 1) ** min(length, index // (level + 1))
                                for level in range(2, index))
            check(shifted_prefix(index, length) == prefix_layer, ('shifted prefix layers', index, length))
        quarter = index // 4
        row = index - quarter
        check(2 * shifted_prefix(row, quarter) >= shifted_prefix(row, row // 2),
              ('antidiagonal lower bound', index))

    print('Plateau inequality: exact integer checks for n=1..500.')
    print('Ordinary products, shifted prefixes, and the antidiagonal lower bound: exact checks for n=1..150.')
    for index in range(1, 501):
        ceiling_ratio = Fraction(prod(ceiling_factors(index + 1)), prod(ceiling_factors(index)))
        divisor_product = prod(Fraction(divisor + 1, divisor)
                               for divisor in range(1, index + 1) if index % divisor == 0)
        check(ceiling_ratio == divisor_product, ('ceiling ratio', index))
    print('Ceiling product ratio identity: exact rational checks for n=1..500.')
    if args.ordinary:
        compare(args.ordinary, lambda index: sum(prefixes(index // divisor
                                                          for divisor in range(1, index + 1))))
    if args.weighted:
        compare(args.weighted, lambda index: sum(prefixes(2 * (index // divisor)
                                                          for divisor in range(1, index + 1))))
    if args.shifted:
        compare(args.shifted, lambda index: sum(prefixes(index // divisor - 1
                                                         for divisor in range(1, index // 2 + 1))))
    if args.diagonal:
        compare(args.diagonal, diagonal)
    if args.even_border:
        compare(args.even_border, lambda index: shifted_prefix(2 * index, index))
    if args.odd_border:
        compare(args.odd_border, lambda index: shifted_prefix(2 * index + 1, index))


if __name__ == '__main__':
    main()
