import random

def insertion_sort(lst):
    result = []
    for item in lst:
        inserted = False
        index = 0
        while not inserted and index < len(result):
            if item < result[index]:
                result.insert(index, item)
                inserted = True
            index += 1
        if not inserted:
            result.append(item)
    return result
def generate_list(size):
    """Returnerar en lista med slumpade helta"""
    return [random.randint(0, 1_000_000) for _ in range(size)]