# heap sort
# O(n log n)
from utils.frames import make_frame

def heap_sort(arr):
    frames = []
    a = arr[:]
    n = len(a)
    step = 0

    # --- Phase 1: Build Max Heap ---
    
    frames.append(make_frame(
        step,
        "PHASE 1: Build Max Heap. Rearranging array to satisfy the Max Heap property.",
        a.copy(),
        highlight=list(range(n))
    ))
    step += 1
    
    # Build a maxheap (start from the last non-leaf node, which is at index n//2 - 1)
    for i in range(n // 2 - 1, -1, -1):
        step = _heapify(a, n, i, frames, step, phase="Build")

    frames.append(make_frame(
        step,
        "Max Heap built successfully.",
        a.copy(),
        highlight=[0] # Highlight the root (the maximum element)
    ))
    step += 1
    
    # --- Phase 2: Sort Down (One by one extract elements from the heap) ---

    frames.append(make_frame(
        step,
        "PHASE 2: Sort Down. Extracting max elements and placing them at the end.",
        a.copy(),
        highlight=[]
    ))
    step += 1

    for i in range(n - 1, 0, -1):
        # Frame before swap
        frames.append(make_frame(
            step,
            f"Extract Max: Swap root (a[0]) with last element a[{i}].",
            a.copy(),
            pointers={'root': 0, 'end': i},
            highlight=[0, i]
        ))
        step += 1
        
        # Swap current root with the end of the unsorted section
        a[i], a[0] = a[0], a[i] 

        # Frame after swap and before heapify
        frames.append(make_frame(
            step,
            f"Swapped. {a[i]} is now sorted. Heap size reduced to {i}.",
            a.copy(),
            pointers={'sorted_element': i},
            highlight=list(range(i)) # Highlight the remaining heap
        ))
        step += 1
        
        # Call max heapify on the reduced heap
        step = _heapify(a, i, 0, frames, step, phase="Sort")

    # Final state
    frames.append(make_frame(
        step,
        "Array is fully sorted.",
        a.copy(),
        highlight=list(range(n))
    ))
    
    return frames

# --- Helper Function for Heapifying ---

def _heapify(a, n, i, frames, start_step, phase):
    """
    To heapify a subtree rooted with node i which is an index in a[]. 
    n is size of heap
    """
    step = start_step
    largest = i      # Initialize largest as root
    l = 2 * i + 1    # Left child index
    r = 2 * i + 2    # Right child index
    
    # Track the current root being heapified
    current_root_description = "Fixing violation" if phase == "Sort" else "Heapifying subtree"
    
    # Find the largest among root, left child, and right child
    
    # Check if left child exists and is greater than root
    if l < n:
        # Frame 1: Compare root with left child
        frames.append(make_frame(
            step,
            f"{current_root_description} a[{i}] vs a[{l}] (left child).",
            a.copy(),
            pointers={'root': i, 'left_child': l},
            highlight=[i, l]
        ))
        step += 1
        
        if a[l] > a[largest]:
            largest = l
            
    # Check if right child exists and is greater than the current largest
    if r < n:
        # Frame 2: Compare current largest with right child
        frames.append(make_frame(
            step,
            f"{current_root_description} a[{largest}] vs a[{r}] (right child).",
            a.copy(),
            pointers={'current_max': largest, 'right_child': r},
            highlight=[largest, r]
        ))
        step += 1
        
        if a[r] > a[largest]:
            largest = r

    # If the largest is not root, swap and continue heapifying
    if largest != i:
        # Frame 3: Before swap
        frames.append(make_frame(
            step,
            f"Heap violation: Largest element is a[{largest}]. Swapping with root a[{i}].",
            a.copy(),
            pointers={'root': i, 'largest': largest},
            highlight=[i, largest]
        ))
        step += 1
        
        a[i], a[largest] = a[largest], a[i]  # Swap
        
        # Frame 4: After swap
        frames.append(make_frame(
            step,
            "Swapped. Recurse down to fix the new subtree.",
            a.copy(),
            highlight=[i, largest]
        ))
        step += 1

        # Recursively heapify the affected sub-tree
        step = _heapify(a, n, largest, frames, step, phase)
        
    return step