# insertion sort
# O(n^2)
from utils.frames import make_frame

def insertion_sort(arr):
    frames = []
    step = 0
    a = arr[:]
    
    n = len(a)
    
    # Outer loop: Iterate through the array starting from the second element (i=1)
    for i in range(1, n):
        key = a[i]
        j = i - 1
        
        # Frame 1: Before starting the comparisons for the current 'key'
        frames.append(make_frame(
            step,
            f"Start: Selecting key {key} (index {i}). Sorted portion is a[0..{i-1}].",
            a.copy(),
            pointers={'key_index': i},
            highlight=list(range(i)) # Highlight the current sorted portion
        ))
        step += 1

        # Inner loop: Shift elements greater than 'key' to the right
        while j >= 0 and a[j] > key:
            # Frame 2: Before the shift (Comparing a[j] with key)
            frames.append(make_frame(
                step,
                f"Compare: a[{j}] ({a[j]}) > key ({key}). Shifting right.",
                a.copy(),
                pointers={'comparison_index': j, 'key_value': i}, # Using 'key_value' to point to 'i' index
                highlight=[j, i]
            ))
            step += 1

            # Perform the shift
            a[j + 1] = a[j]
            j -= 1
            
        # After the while loop, a[j+1] is the correct place to insert 'key'

        # Frame 3: After the shifts and before the insertion
        # This frame shows the gap where the key will be placed
        frames.append(make_frame(
            step,
            f"Gap created for key {key}. Inserting at index {j+1}.",
            a.copy(),
            pointers={'insertion_index': j + 1},
            highlight=list(range(i))
        ))
        step += 1
        
        # Perform the insertion
        a[j + 1] = key
        
        # Frame 4: After the key is inserted
        frames.append(make_frame(
            step,
            f"Inserted key {key} at index {j+1}.",
            a.copy(),
            highlight=list(range(i + 1)) # Highlight the new, larger sorted portion
        ))
        step += 1

    # Final frame
    frames.append(make_frame(
        step,
        "Array is fully sorted.",
        a.copy(),
        highlight=list(range(n))
    ))
    
    return frames