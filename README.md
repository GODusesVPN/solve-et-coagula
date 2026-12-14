# Solve et Coagula

*Can a machine loosen its assumptions without lowering its standards of evidence?*

[Read the essay](ESSAY.md) · [Principles](FIRST_PRINCIPLES.md) · [Mathematics](MATHEMATICAL_FRAMEWORK.md) · [Sources](REFERENCES.md)

PSYCHE is a small experiment in revisable belief. Two departments blame each other for delays. What if the trouble lies in how their calendars interact?

From the repository root, with Python 3.10+ and no dependencies:

```sh
python -m experiments.delay
python -m unittest discover -s tests -v
```

The first comparison changes confidence without adding explanations. The second adds three interaction rules. On the four synthetic cases, either department alone makes two errors. Exclusive OR makes none. The example deliberately favours that rule. Change the outcomes in the demo to test a different world.

This is a teaching model, not evidence about human consciousness or a trained language model.
