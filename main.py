#!/usr/bin/env python3
"""Tiny Roman Numerals - decimal <-> canonical Roman, INVALID for anything else."""
import sys, os, glob

TABLE = [(1000, 'M'), (900, 'CM'), (500, 'D'), (400, 'CD'), (100, 'C'),
         (90, 'XC'), (50, 'L'), (40, 'XL'), (10, 'X'), (9, 'IX'),
         (5, 'V'), (4, 'IV'), (1, 'I')]
VALUES = {'I': 1, 'V': 5, 'X': 10, 'L': 50, 'C': 100, 'D': 500, 'M': 1000}


def read_input():
    if len(sys.argv) > 1:
        with open(sys.argv[1]) as f:
            return f.read(), None
    ins = glob.glob('/input/*.in')
    if len(ins) == 1:
        with open(ins[0]) as f:
            data = f.read()
        stem = os.path.splitext(os.path.basename(ins[0]))[0]
        return data, '/output/%s.out' % stem
    return sys.stdin.read(), None


def write_output(text, outpath):
    if outpath:
        os.makedirs('/output', exist_ok=True)
        with open(outpath, 'w') as f:
            f.write(text)
    else:
        sys.stdout.write(text)


def to_roman(n):
    out = []
    for val, sym in TABLE:
        while n >= val:
            out.append(sym); n -= val
    return ''.join(out)


def convert(token):
    if not token or any(ch.isspace() for ch in token):
        return 'INVALID'
    if all('0' <= ch <= '9' for ch in token):
        if len(token) > 1 and token[0] == '0':
            return 'INVALID'
        n = int(token)
        if 1 <= n <= 3999:
            return to_roman(n)
        return 'INVALID'
    if all(ch in VALUES for ch in token):
        # parse with subtractive rule
        total = 0
        for i, ch in enumerate(token):
            v = VALUES[ch]
            if i + 1 < len(token) and VALUES[token[i + 1]] > v:
                total -= v
            else:
                total += v
        if 1 <= total <= 3999 and to_roman(total) == token:
            return str(total)
        return 'INVALID'
    return 'INVALID'


def main():
    data, outpath = read_input()
    out = []
    for line in data.splitlines():
        token = line.strip()
        if token == '':
            continue
        # 'X I' style: strip only ends, inner spaces make it invalid.
        # convert() checks for whitespace in the (end-stripped) token.
        out.append(convert(token))
    write_output(('\n'.join(out) + '\n') if out else '', outpath)


if __name__ == '__main__':
    main()
