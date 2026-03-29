from vecka6b.functions import insertion_sort, generate_list

def test_insertion_sort_perf_100ms(benchmark):
    data = generate_list(2000) # justera vid behov
    result = benchmark(insertion_sort, data)
    assert result == sorted(data)

def test_insertion_sort_perf_1000(benchmark):
    data = generate_list(1000)
    benchmark(insertion_sort, data)

def test_insertion_sort_perf_2000(benchmark):
    data = generate_list(2000)
    benchmark(insertion_sort, data)

def test_insertion_sort_perf_3000(benchmark):
    data = generate_list(3000)
    benchmark(insertion_sort, data)