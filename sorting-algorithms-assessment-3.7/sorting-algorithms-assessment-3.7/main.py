"""
Assessment 3.7: Sorting Algorithms
Full Name : Cedric Lim
Method    : Bubble Sort

Rules
  - Build an array from the letters of the full name.
  - Two arrays: unsorted and sorted.
  - Duplicate letters are discarded.
  - Symbols (spaces, digits, punctuation) are excluded.
"""

FULL_NAME = "Cedric Lim"


def build_unsorted_array(name):
    """Keep only letters, discard duplicates (case-insensitive), keep original order."""
    letters = []
    for ch in name:
        if not ch.isalpha():          # exclude symbols / spaces / digits
            continue
        ch = ch.upper()
        if ch not in letters:         # discard duplicate letters
            letters.append(ch)
    return letters


def bubble_sort(arr):
    """Sort a copy of the array in ascending order using Bubble Sort."""
    data = arr[:]                     # keep the unsorted array untouched
    n = len(data)
    for i in range(n - 1):
        swapped = False
        for j in range(n - 1 - i):
            if data[j] > data[j + 1]:
                data[j], data[j + 1] = data[j + 1], data[j]
                swapped = True
        print(f"  Pass {i + 1}: {data}")
        if not swapped:               # already sorted, stop early
            break
    return data


def main():
    unsorted_array = build_unsorted_array(FULL_NAME)

    print(f"Full Name       : {FULL_NAME}")
    print(f"Unsorted array  : {unsorted_array}")
    print("Sorting (Bubble Sort):")
    sorted_array = bubble_sort(unsorted_array)
    print(f"Sorted array    : {sorted_array}")


if __name__ == "__main__":
    main()
