# api/server.py (Updated)
from fastapi import FastAPI, HTTPException
from utils.data_generator import generate_data
# Import all your algorithms
from algorithms.sorting.bubble_sort import bubble_sort
from algorithms.sorting.insertion_sort import insertion_sort 
# ... import all other algorithms

app = FastAPI()

# Map the algorithm name string to the actual function
ALGORITHM_MAP = {
    "bubble_sort": bubble_sort,
    "insertion_sort": insertion_sort,
    # Add all others here:
    # "merge_sort": merge_sort,
    # "quick_sort": quick_sort,
    # ...
}

@app.get("/api/v1/{algorithm_name}")
def run_algorithm(
    algorithm_name: str, 
    size: int = 15, 
    data_type: str = "number",
    is_sorted: bool = False
):
    """Dynamically runs any implemented algorithm based on the name and parameters."""
    if algorithm_name not in ALGORITHM_MAP:
        raise HTTPException(status_code=404, detail="Algorithm not found.")
    
    # 1. Generate the initial data
    initial_data = generate_data(data_type, size, is_sorted)
    
    # 2. Call the correct algorithm function
    algorithm_func = ALGORITHM_MAP[algorithm_name]
    
    # Note: Make sure the function can handle both numbers and letters if needed
    frames = algorithm_func(initial_data)
    
    # 3. Return the visualization frames
    return {
        "algorithm": algorithm_name,
        "initial_data": initial_data,
        "frames": frames
    }