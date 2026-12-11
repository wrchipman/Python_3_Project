| Mistake | What you see | Fix |
|---|---|---|
| `Depends(get_notes())` in `read_note` | Importing the module fails: `TypeError ... is not a callable object` (a2_depends.out.txt), because FastAPI was handed a NoteStore instead of a function. | `Depends(get_notes)` |
| `NoteIn.id` | The client picks the id, so a POST silently replaces someone else's note. | Remove `id`; the server assigns it. |
| Path typed into `get_notes` | Tests and deployments cannot point the service at another database. | Read `NOTE_DB`, keep the old path as the default. |
| `remove_note` has no key check | Anyone can delete any note. | Add `dependencies=[Depends(check_key)]`. |

The `""` default in `check_key` is a fifth problem: with `NOTE_KEY` unset, an empty
`X-Note-Key` header is accepted. The exercise says there are four.
