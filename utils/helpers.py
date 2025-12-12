# utils/helpers.py

def copy_array(arr):
    return arr[:] if arr else []

def copy_matrix(matrix):
    return [row[:] for row in matrix]

def in_bounds(index, length):
    return 0 <= index < length

def clamp(value, low, high):
    return max(low, min(value, high))

def simple_hash(key, size):
    return hash(key) % size

def parse_int_array(data: str):
    return list(map(int, data.split(",")))

def normalize_graph(adj_list):
    return {str(k): list(v) for k, v in adj_list.items()}

EMPTY = None
NOT_FOUND = -1
