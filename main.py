#!/usr/bin/env python3
"""Writes the One-Shot TypeScript Prompt Formula to /output/entry.txt.

Deterministic: the formula text is baked in below and written verbatim.
"""

import os

FORMULA = (
    "You are a senior TypeScript engineer. Build [APP: what it does, in one line] "
    "for [USER: who uses it] with [STACK: runtime + framework + test runner]. "
    "Non-negotiable: strict TypeScript (strict and noUncheckedIndexedAccess on); "
    "no `any`, no `as` casts, no `@ts-ignore` - model unknowns with discriminated "
    "unions and type guards. Every fallible operation returns Result<T, E> or throws "
    "a typed error; never swallow an error or return null silently. Test first: a "
    "failing test for each behaviour, including the unhappy path, then the smallest code that passes. Small pure "
    "functions, one job each. Before calling it shipped, run `npm run build`, "
    "`npm run lint`, `npm test` - all green, zero warnings. Prove it: paste the test "
    "output, the commands you ran, and name any rule you could not satisfy. If a "
    "rule blocks you, stop and say so - never weaken the rule to pass."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(FORMULA)


if __name__ == "__main__":
    main()
