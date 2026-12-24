import random

from weak_heap_sort import weak_heap_sort


class TestWeakHeapSort:
    def test_an_empty_list_sorts_to_empty(self):
        assert weak_heap_sort([]) == []

    def test_a_single_element_list_is_unchanged(self):
        assert weak_heap_sort([42]) == [42]

    def test_an_already_sorted_list_stays_sorted(self):
        assert weak_heap_sort([1, 2, 3, 4, 5]) == [1, 2, 3, 4, 5]

    def test_a_reverse_sorted_list_gets_sorted(self):
        assert weak_heap_sort([5, 4, 3, 2, 1]) == [1, 2, 3, 4, 5]

    def test_duplicate_values_are_preserved(self):
        assert weak_heap_sort([3, 1, 3, 1, 3]) == [1, 1, 3, 3, 3]

    def test_all_equal_values(self):
        assert weak_heap_sort([7, 7, 7, 7]) == [7, 7, 7, 7]

    def test_negative_and_positive_values(self):
        assert weak_heap_sort([-5, 3, -1, 0, 8, -9]) == [-9, -5, -1, 0, 3, 8]

    def test_the_input_list_is_not_mutated(self):
        original = [5, 3, 1, 4, 2]
        snapshot = list(original)
        weak_heap_sort(original)
        assert original == snapshot

    def test_a_larger_list_sorts_correctly(self):
        values = list(range(200, 0, -1))
        assert weak_heap_sort(values) == list(range(1, 201))


class TestRandomStressAgainstSortedBuiltin:
    def test_many_random_lists_match_the_sorted_builtin(self):
        """The core correctness property: weak_heap_sort's output
        must match Python's own sorted() for every input, across
        many random sizes and value ranges - exactly what the
        build phase's distinguished-ancestor merges and each
        extraction's descend-then-merge-back-up must preserve."""
        rng = random.Random(0)
        for _ in range(500):
            n = rng.randint(0, 100)
            values = [rng.randint(-1000, 1000) for _ in range(n)]
            assert weak_heap_sort(values) == sorted(values)
