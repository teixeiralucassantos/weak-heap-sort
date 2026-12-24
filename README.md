# weak-heap-sort

Weak-heap sort - built entirely from scratch - an in-place
comparison sort that, like heapsort, repeatedly extracts the
maximum into a growing sorted suffix, but needs noticeably fewer
comparisons per extraction by relaxing the binary heap's
invariant.

## Decisions worth knowing

- **A weaker invariant, one reversal bit per node**: a binary max-
  heap requires every node to be at least as large as *both* its
  children. A weak heap only requires it to be at least as large as
  *one* - its single "weak-heap child", chosen via a reversal bit
  `r[j]` that picks between `2j` and `2j+1`.
- **One merge primitive for both phases**: `merge(i, j)` swaps
  `a[i]` and `a[j]` (flipping `r[j]`) if `a[i] < a[j]` - this one
  comparison-and-maybe-swap is all both building the initial weak
  heap and every extraction's restore step need.
- **Cheaper extraction**: after swapping the root into the
  shrinking array's last live slot, restoring the invariant walks
  down the new root's distinguished path to the bottom once, then
  merges back up along that same path - unlike a binary heap's
  sift-down, which compares against *both* children at every level.

## Usage

```python
from weak_heap_sort import weak_heap_sort

weak_heap_sort([5, 3, 1, 4, 2])   # [1, 2, 3, 4, 5] - returns a new list
```

## Tests

`pytest` (10 tests) plus an end-to-end demo: an exam-score-ranking
scenario with duplicate scores, already-sorted and reverse-sorted
inputs, and 300 random lists checked against Python's `sorted()`.

- `test_many_random_lists_match_the_sorted_builtin` is the
  strongest available correctness check - matching output against
  `sorted()` across many random sizes and value ranges, which is
  exactly what the build phase's merges and each extraction's
  descend-then-merge-back-up must preserve.

## Known limitations

- Not a stable sort - the relative order of equal elements is not
  guaranteed to be preserved.
- Returns a new sorted list rather than sorting the caller's list
  in place, for a safer, more predictable API, at the cost of an
  O(n) copy up front (the sort itself still only uses O(1) extra
  space beyond that copy and the reversal-bit array).
