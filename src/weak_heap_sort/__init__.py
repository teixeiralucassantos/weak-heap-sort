"""In-place sort via a weak heap, using per-node reversal bits to cut comparisons, built from scratch."""

from .weak_heap_sort import weak_heap_sort

__version__ = "0.1.0"

__all__ = ["weak_heap_sort"]
