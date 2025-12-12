# quick sort
# O(n log n) average, O(n^2) worst case
from utils.frames import make_frame

def quick_sort(arr):
    frames = []
    
    # Start the recursive sort
    a = arr[:]
    n = len(a)
    _quick_sort_recursive(a, 0, n - 1, frames, start_step=0)
    
    # Final state
    frames.append(make_frame(
        frames[-1]["step"] + 1 if frames else 0,
        "Array is fully sorted.",
        a,
        highlight=list(range(n))
    ))
    
    return frames

# --- Helper Function for Visualization and Recursion ---

def _quick_sort_recursive(a, low, high, frames, start_step):
    """
    Performs the recursive sorting, capturing frames.
    low and high are the boundary indices of the current subarray.
    """
    step = start_step

    if low < high:
        # Frame 1: Partition Step Initiation
        frames.append(make_frame(
            step,
            f"Partition: Subarray a[{low}..{high}] selected. Choosing pivot (a[{high}]).",
            a.copy(),
            pointers={'low': low, 'high': high, 'pivot': high},
            highlight=list(range(low, high + 1))
        ))
        step += 1
        
        # pi is partitioning index, a[pi] is now at right place
        pi, step = _partition(a, low, high, frames, step)

        # Recursively sort elements before and after partition
        step = _quick_sort_recursive(a, low, pi - 1, frames, step)
        step = _quick_sort_recursive(a, pi + 1, high, frames, step)
        
    return step

# --- Helper Function for Partitioning ---

def _partition(a, low, high, frames, start_step):
    """
    Takes the last element as pivot, places the pivot element at its
    correct position in sorted array, and places all smaller (smaller than pivot)
    to left of pivot and all greater elements to right of pivot.
    """
    step = start_step
    pivot = a[high]  # Pivot is the last element
    i = low - 1      # Index of smaller element
    
    # Frame 2: Partition variables setup
    frames.append(make_frame(
        step,
        f"Partition Setup: Pivot={pivot} (index {high}). i={i} (boundary for smaller elements).",
        a.copy(),
        pointers={'pivot': high, 'i': i, 'low': low},
        highlight=[high]
    ))
    step += 1

    # Iterate through the elements from 'low' up to 'high-1'
    for j in range(low, high):
        
        # Frame 3: Comparison step
        frames.append(make_frame(
            step,
            f"Compare: a[{j}] ({a[j]}) vs Pivot ({pivot}).",
            a.copy(),
            pointers={'pivot': high, 'i': i, 'j': j},
            highlight=[high, j]
        ))
        step += 1

        # If current element is smaller than or equal to pivot
        if a[j] <= pivot:
            # Increment index of smaller element
            i += 1
            
            # Swap a[i] and a[j]
            a[i], a[j] = a[j], a[i]
            
            # Frame 4: Swap step
            frames.append(make_frame(
                step,
                f"Swap: a[{j}] was <= pivot, swapping a[{i}] ({a[i]}) and a[{j}] ({a[j]}).",
                a.copy(),
                pointers={'pivot': high},
                highlight=[i, j]
            ))
            step += 1

    # Frame 5: Final Pivot Placement (before swap)
    frames.append(make_frame(
        step,
        f"Partition End: Placing pivot. Swap a[{i+1}] ({a[i+1]}) with pivot a[{high}] ({a[high]}).",
        a.copy(),
        pointers={'pivot': high, 'insert_point': i + 1},
        highlight=[high, i + 1]
    ))
    step += 1

    # Put the pivot element in its correct position
    a[i + 1], a[high] = a[high], a[i + 1]
    
    # Frame 6: Pivot placed correctly
    frames.append(make_frame(
        step,
        f"Pivot Placed: Pivot {pivot} is now at its correct sorted position: index {i + 1}.",
        a.copy(),
        pointers={'correct_pivot_pos': i + 1},
        highlight=[i + 1]
    ))
    step += 1

    # Return the index of the pivot's new location
    return i + 1, step