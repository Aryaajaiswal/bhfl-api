"""
Mathematical utilities for BFHL API
"""

import math
from functools import reduce


def generate_fibonacci(n):
    """
    Generate Fibonacci series up to n-th term
    
    Args:
        n: The position in the Fibonacci sequence
        
    Returns:
        List of Fibonacci numbers from position 0 to n
    """
    if n == 0:
        return [0]
    elif n == 1:
        return [0, 1]
    
    fib = [0, 1]
    for i in range(2, n + 1):
        fib.append(fib[i - 1] + fib[i - 2])
    
    return fib


def filter_primes(arr):
    """
    Filter and return only prime numbers from the array
    
    Args:
        arr: List of integers
        
    Returns:
        List of prime numbers from the input array
    """
    def is_prime(num):
        if num < 2:
            return False
        if num == 2:
            return True
        if num % 2 == 0:
            return False
        
        for i in range(3, int(math.sqrt(num)) + 1, 2):
            if num % i == 0:
                return False
        return True
    
    return [num for num in arr if is_prime(num)]


def calculate_lcm(arr):
    """
    Calculate Least Common Multiple of all numbers in array
    
    Args:
        arr: List of integers
        
    Returns:
        LCM of all numbers in the array
    """
    def lcm_two(a, b):
        return abs(a * b) // math.gcd(a, b)
    
    return reduce(lcm_two, arr)


def calculate_hcf(arr):
    """
    Calculate Highest Common Factor (GCD) of all numbers in array
    
    Args:
        arr: List of integers
        
    Returns:
        HCF/GCD of all numbers in the array
    """
    return reduce(math.gcd, arr)
