# merge sort
# O(n log n)
from utils.frames import make_frame

def merge_sort(arr):
    frames = []
    
    # Start the recursive sort and collect the frames
    _merge_sort_recursive(arr[:], 0, len(arr) - 1, frames, start_step=0)
    
    # Final state
    frames.append(make_frame(
        frames[-1]["step"] + 1 if frames else 0, # Increment step from the last frame
        "Array is fully sorted.",
        arr,
        highlight=list(range(len(arr)))
    ))
    
    return frames

# --- Helper Function for Visualization and Recursion ---

def _merge_sort_recursive(a, l, r, frames, start_step):
    """
    Performs the recursive splitting and merging, capturing frames.
    l and r are the left and right indices of the current subarray.
    """
    step = start_step

    if l < r:
        m = (l + r) // 2  # Find the middle point
        
        # Frame 1: Divide step
        frames.append(make_frame(
            step,
            f"Divide: Splitting subarray a[{l}..{r}] into left a[{l}..{m}] and right a[{m+1}..{r}].",
            a.copy(),
            pointers={'left': l, 'middle': m, 'right': r},
            highlight=list(range(l, r + 1))
        ))
        step += 1

        # Recursively sort the first and second halves
        step = _merge_sort_recursive(a, l, m, frames, step)
        step = _merge_sort_recursive(a, m + 1, r, frames, step)

        # Merge the sorted halves
        step = _merge(a, l, m, r, frames, step)
        
    return step

# --- Helper Function for Merging ---

def _merge(a, l, m, r, frames, start_step):
    """
    Merges two sorted subarrays a[l..m] and a[m+1..r].
    """
    step = start_step
    
    n1 = m - l + 1
    n2 = r - m
    
    # Create temp arrays and copy data
    L = a[l : l + n1]
    R = a[m + 1 : m + 1 + n2]
    
    # Initial indices for the subarrays and merged array
    i = 0   # Initial index of first subarray (L)
    j = 0   # Initial index of second subarray (R)
    k = l   # Initial index of merged subarray (a[l..r])
    
    # Frame 2: Start Merge
    frames.append(make_frame(
        step,
        f"Merge: Starting merge of L={L} and R={R} into a[{l}..{r}].",
        a.copy(),
        pointers={'left_array_start': l, 'right_array_start': m + 1},
        highlight=list(range(l, r + 1))
    ))
    step += 1

    # Copy data to temp arrays L[] and R[]
    
    # Merge the temp arrays back into a[l..r]
    while i < n1 and j < n2:
        # Frame 3: Comparison
        frames.append(make_frame(
            step,
            f"Compare: L[{i}] ({L[i]}) vs R[{j}] ({R[j]}).",
            a.copy(),
            pointers={'L_index': l + i, 'R_index': m + 1 + j},
            highlight=[l + i, m + 1 + j] # Highlight elements being compared
        ))
        step += 1
        
        # Determine the smaller element and place it in the array 'a'
        if L[i] <= R[j]:
            a[k] = L[i]
            # Frame 4: Transfer L[i]
            frames.append(make_frame(
                step,
                f"Transfer: {a[k]} from L[{i}] to a[{k}].",
                a.copy(),
                pointers={'transfer_to': k},
                highlight=[k]
            ))
            i += 1
        else:
            a[k] = R[j]
            # Frame 5: Transfer R[j]
            frames.append(make_frame(
                step,
                f"Transfer: {a[k]} from R[{j}] to a[{k}].",
                a.copy(),
                pointers={'transfer_to': k},
                highlight=[k]
            ))
            j += 1
        
        step += 1
        k += 1
    
    # Copy the remaining elements of L[], if there are any
    while i < n1:
        a[k] = L[i]
        frames.append(make_frame(
            step,
            f"Transfer Remaining: {a[k]} from L[{i}] to a[{k}].",
            a.copy(),
            pointers={'transfer_to': k},
            highlight=[k]
        ))
        step += 1
        i += 1
        k += 1

    # Copy the remaining elements of R[], if there are any
    while j < n2:
        a[k] = R[j]
        frames.append(make_frame(
            step,
            f"Transfer Remaining: {a[k]} from R[{j}] to a[{k}].",
            a.copy(),
            pointers={'transfer_to': k},
            highlight=[k]
        ))
        step += 1
        j += 1
        k += 1
        
    # Frame 6: Merge Complete
    frames.append(make_frame(
        step,
        f"Merge Complete: Subarray a[{l}..{r}] is now sorted.",
        a.copy(),
        highlight=list(range(l, r + 1)) # Highlight the fully merged portion
    ))
    step += 1
        
    return step