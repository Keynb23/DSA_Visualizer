# utils/data_generator.py

import random
import string

def generate_data(data_type, size, is_sorted=False):
    """Generates a list of random data."""
    if data_type == 'number':
        data = random.sample(range(1, 100), size) # Generates 'size' unique numbers between 1 and 99
        if is_sorted:
            data.sort()
        return data
    
    elif data_type == 'letter':
        # Generates 'size' random uppercase letters
        data = random.choices(string.ascii_uppercase, k=size)
        return data
    
    return []