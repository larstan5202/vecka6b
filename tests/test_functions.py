from vecka6b.functions import insertion_sort
def test_insertion_sort_empty():
    assert insertion_sort([]) == []

def test_insertion_sort_single():
    assert insertion_sort([10]) == [10]

def test_insertion_sort_reverse():
    assert insertion_sort([10, 8, 6, 4, 2, 0]) == [0, 2, 4, 6, 8, 10]