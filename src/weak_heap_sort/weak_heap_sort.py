"""Weak-heap sort - built from scratch - an in-place comparison
sort that, like heapsort, repeatedly extracts the maximum into a
growing sorted suffix, but needs noticeably fewer comparisons per
extraction by relaxing the binary heap's invariant.

## A weaker invariant, one reversal bit per node

A binary (max-)heap requires every node to be at least as large
as BOTH its children. A weak heap only requires it to be at least
as large as ONE of them - its single "weak-heap child" - chosen
per node via a **reversal bit**: node `j`'s weak-heap child is
`2*j + r[j]`, so flipping `r[j]` swaps which of the two ordinary
binary-tree children counts as the constrained one. This relaxed
invariant is cheaper to restore after an extraction: sifting down
only has to walk one distinguished path to the bottom and merge
back up along it, rather than repeatedly comparing both children
at every level.

## Build and sift-down both reduce to one "merge" primitive

`merge(i, j)`: if `a[i] < a[j]`, swap them and flip `r[j]` - this
is the only comparison primitive the whole sort needs. Building the
initial weak heap is one merge per node, from the bottom up, against
each node's "distinguished ancestor" (found by walking up while a
node is its half-tree parent's *unconstrained* child). Each
extraction swaps the root into the shrinking array's last live
slot, walks down the new root's distinguished path to find where
restoring the invariant must start, then merges back up that same
path to the root.
"""

from __future__ import annotations

__all__ = ["weak_heap_sort"]


def weak_heap_sort(items: list) -> list:
    """Returns a new list holding `items` sorted in ascending
    order, via an in-place weak-heap sort on a working copy."""
    array = list(items)
    n = len(array)
    if n <= 1:
        return array

    reverse_bits = [0] * n

    def distinguished_ancestor(j: int) -> int:
        while j > 0 and j % 2 == reverse_bits[j // 2]:
            j //= 2
        return j // 2

    def merge(i: int, j: int) -> None:
        if array[i] < array[j]:
            array[i], array[j] = array[j], array[i]
            reverse_bits[j] = 1 - reverse_bits[j]

    for i in range(n - 1, 0, -1):
        merge(distinguished_ancestor(i), i)

    for active_size in range(n - 1, 0, -1):
        array[0], array[active_size] = array[active_size], array[0]

        if active_size < 2:
            continue

        j = 1
        while j < active_size:
            next_j = 2 * j + reverse_bits[j]
            if next_j >= active_size:
                break
            j = next_j

        while j > 0:
            merge(0, j)
            j //= 2

    return array
