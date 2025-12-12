# bubble sort
# O(n^2)
from utils.frames import make_frame

def bubble_sort(arr):
    
    frames = []
    step = 0
    a = arr[:]  # copy to avoid mutating original

    n = len(a)
    for i in range(n):
        for j in range(n - i - 1):
            frames.append(make_frame(
                step, 
                f"Comparing a[{j}] and a[{j+1}]", 
                a.copy(),
                pointers={"j": j, "j+1": j+1}
            ))
            step += 1

            if a[j] > a[j+1]:
                a[j], a[j+1] = a[j+1], a[j]
                frames.append(make_frame(
                    step,
                    f"Swapped {a[j]} and {a[j+1]}",
                    a.copy(),
                    highlight=[j, j+1]
                ))
                step += 1

    return frames
