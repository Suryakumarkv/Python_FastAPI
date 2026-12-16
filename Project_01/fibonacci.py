"""Recursive Fibonacci series generator."""


def fibonacci(n):
    """
    Return the nth Fibonacci number using pure recursion.

    Parameters
    ----------
    n : int
        Position in the sequence (0-indexed).
        - fibonacci(0) -> 0
        - fibonacci(1) -> 1
        - fibonacci(5) -> 5

    Returns
    -------
        int
            The Fibonacci number at index n.
    """
    if n <= 0:
        return 0
    elif n == 1:
        return 1
    else:
        return fibonacci(n - 1) + fibonacci(n - 2)


if __name__ == "__main__":
    try:
        n = int(input("Enter the term position (e.g., 10): "))
        print(f"F({n}) = {fibonacci(n)}")
    except ValueError:
        print("Please enter a valid integer.")


#For fibonacci series, the sequence starts with 0 and 1, and each subsequent number is the sum of the previous two. The function `fibonacci(n)` computes the nth Fibonacci number using recursion.
