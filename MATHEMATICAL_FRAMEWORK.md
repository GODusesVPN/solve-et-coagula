# What survives the return?

## 1. Relaxation

For nonnegative weights with positive mass, `q_i = w_i^a / sum_j(w_j^a)`, with `0 < a <= 1`. At 1 this normalises the weights. At 0.5 the odds 9:1 become 3:1. Zero remains zero. No amount of flattening can introduce a missing explanation.

## 2. Expansion and coding

The baseline predicts either input A or B. The second family offers XOR, AND and OR. For n binary outcomes and e mistakes, given the inputs and rule catalogue, encode:

- one bit for the family;
- `log2(m)` bits for the rule among m family members;
- `log2(n+1)` bits for the error count;
- `log2(comb(n,e))` bits to locate the errors.

These are ideal code lengths. `bits` drops the common family bit. For equal error counts a relational rule costs about 0.585 extra bits. This penalty depends on the chosen catalogue. Selection ranks only these five rules. A consistently inverted predictor could compress well, so code length alone is not a deployment criterion.

## 3. Return

Freeze both sets of minimisers before scoring the evaluation rows. Margin = fewest evaluation errors among baseline training winners minus most errors among expanded training winners. Positive means every expanded winner beats every baseline winner. This deliberately pessimistic comparison is not an expected gain.

For a concrete reversal, train on XOR and evaluate on A. The expanded winner makes two errors; the best baseline winner makes none. Keep XOR unchanged instead and the margin is +2.

## 4. Limits

The 16 worlds assign a binary outcome to each of four input pairs. Training and evaluation share inputs; they can differ in labels. This tests rule changes, not extrapolation to unseen inputs. Real evaluation requires a predeclared catalogue, a tie policy and untouched future observations. This experiment measures neither neural entropy nor felt certainty.
