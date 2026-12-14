# Solve et Coagula

*Can a machine loosen its assumptions without lowering its standards of evidence?*

[The Machine That Learned to Forget](ESSAY.md) · [Principles](FIRST_PRINCIPLES.md) · [Methods](MATHEMATICAL_FRAMEWORK.md) · [Reading](REFERENCES.md)

## The cost of a revelation

Two offices blame each other for delays. Suppose the files stall only when their procedures differ. Neither office alone explains the pattern. A relation does: exclusive OR.

That example was built to make discovery look easy. What happens when the pattern changes tomorrow?

PSYCHE now tests every pairing of 16 binary training worlds with 16 evaluation worlds. Under the conservative tie rule below, expansion earns a positive margin in 28 pairs, zero in 112 and a negative margin in 116. A negative margin means at least one expanded winner loses to a baseline winner. It does not mean every expanded winner loses.

| Margin in errors saved | -2 | -1 | 0 | +1 | +2 |
|---|---:|---:|---:|---:|---:|
| World pairs | 52 | 64 | 112 | 16 | 12 |

These counts describe an exhaustive artificial grid, not the odds of discovery in practice. Every possible future gets equal weight, even one that reverses every observation. Ties are resolved against the challenger. The point is to make failure inspectable.

## Run locally

Python 3.10+, standard library only. From the repository root:

```sh
python -m experiments.delay
python -m psyche.audit
python -m unittest discover -s tests -v
```

`relax` redistributes confidence. `compare` adds fixed candidate rules. `select` charges for describing a rule and its mistakes. `audit` checks the frozen choices on another table. The weights do not drive selection; these are separate demonstrations. No language model or claim about machine consciousness is involved.
