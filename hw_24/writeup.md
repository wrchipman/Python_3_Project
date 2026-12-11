## Assignment 2, parking report

| Run | Total time | Hot line | Share |
|---|---|---|---|
| original | 0.60 s | `if ticket_id in lost_tickets` | 82% |
| after round one | 0.09 s | `rate = json.loads(RATES_JSON)[kind]` | 70% |
| after round two | 0.03 s | the output line (nothing dominates) | 32% |

Round one changed the data structure: membership in a list scans it, a set does
not. Round two stopped repeating work: the rates never change, so parse them once.

## Assignment 3, memory

| Function | n | Predicted peak | Measured peak |
|---|---|---|---|
| load_weights | 100,000 | ~3 MB | 3.1 MB |
| load_weights | 200,000 | ~6 MB | 6.1 MB |
| stream_weights | 100,000 | under 10 KB | 0.3 KB |
| stream_weights | 200,000 | under 10 KB | 0.3 KB |

No surprise: the list holds every float at once, the generator holds one.

## Assignment 4, hit rates

The table is in a4.out.txt. With uniform requests the hit rate is roughly cache
size divided by 100 keys, so a small cache buys almost nothing. With popular keys
a 10-entry cache already serves about a third and 20 entries about half. A small
cache pays when a few keys dominate.
