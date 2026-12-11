| Test | Predicted failing example | Why Hypothesis lands there |
|---|---|---|
| test_a | n=1000 | the smallest integer that fails |
| test_b | s='000' | shortest failing length, each character shrunk to "0" |
| test_c | a=5, b=10 | it shrinks the first argument as far as it can, which forces the second to the maximum |
| test_d | xs=['fish', 'fish', 'fish'] | shortest failing list; sampled_from shrinks toward the first option |
