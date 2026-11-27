# Algorithm for the Sorting Process (Bubble Sort)

**Full Name:** Cedric Lim

## Part A: Build the unsorted array
1. START.
2. Set `name = "Cedric Lim"`. Create an empty array `unsorted`.
3. For each character `ch` in `name`:
   1. If `ch` is not a letter (space, digit, symbol), skip it.
   2. Convert `ch` to uppercase.
   3. If `ch` is already in `unsorted`, skip it (duplicate discarded).
   4. Otherwise, append `ch` to `unsorted`.
4. Result: `unsorted = [C, E, D, R, I, L, M]`

## Part B: Sort the array (Bubble Sort)
1. Copy `unsorted` into `sorted`. Let `n` be the number of elements.
2. Repeat for `i` = 0 to `n - 2`:
   1. Set `swapped = false`.
   2. Repeat for `j` = 0 to `n - 2 - i`:
      - If `sorted[j] > sorted[j + 1]`, swap them and set `swapped = true`.
   3. If `swapped` is false, stop (array is already sorted).
3. Display `unsorted` and `sorted`.
4. END.

## Trace
| Pass | Array |
|------|-------|
| Start | C E D R I L M |
| 1 | C D E I L M R |
| 2 | C D E I L M R (no swaps, stop) |

**Final:** Unsorted `[C, E, D, R, I, L, M]` → Sorted `[C, D, E, I, L, M, R]`

## Flowchart (Mermaid)
```mermaid
flowchart TD
    A([Start]) --> B[Read full name]
    B --> C{Next character?}
    C -- No --> H[Unsorted array done]
    C -- Yes --> D{Is it a letter?}
    D -- No --> C
    D -- Yes --> E{Already in array?}
    E -- Yes --> C
    E -- No --> F[Append uppercase letter] --> C
    H --> I[Copy to sorted array]
    I --> J[Compare neighbors, swap if out of order]
    J --> K{Any swap this pass?}
    K -- Yes --> J
    K -- No --> L[Display unsorted and sorted]
    L --> M([End])
```
