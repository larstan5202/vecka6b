from functions import insertion_sort, generate_list

# Exempel: sortera en liten lista
print(insertion_sort([5, 3, 1, 4,2]))


# Exempel: generera och sortera en slumapad lista
data = generate_list(10)
print("Slumpad lista:", data)
print("Sorterad lista:", insertion _sort(data))