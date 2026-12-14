# Mathematical framework

For nonnegative weights with positive total mass, use `q_i = w_i^a / sum_j(w_j^a)` for `0 < a <= 1`. At 1 this normalises the weights. At 0.5 the odds 9:1 become 3:1. Zero remains zero.

The baseline predicts delay from either binary input. Expand it with XOR, AND and OR. Score each fixed rule by its count of wrong predictions. Lower is better. These are descriptive errors on a constructed truth table, not generalisation estimates.

A larger study could compare description lengths `L(model) + L(data | model)` under a fixed code. The current demo does not measure compression or neural entropy.
