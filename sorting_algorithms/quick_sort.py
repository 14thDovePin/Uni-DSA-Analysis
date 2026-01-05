def quick_sort(arr):
    """
    Sort an array using Quick Sort algorithm.

    Args:
        arr: List of elements to sort

    Returns:
        List: Sorted array
    """
    # Base case: array with 0 or 1 element is already sorted
    if len(arr) <= 1:
        return arr

    # Choose pivot (using last element)
    pivot = arr[-1]

    # Partition array into three parts
    left = []    # Elements less than pivot
    middle = []  # Elements equal to pivot
    right = []   # Elements greater than pivot

    for element in arr:
        if element < pivot:
            left.append(element)
        elif element == pivot:
            middle.append(element)
        else:
            right.append(element)

    # Recursively sort left and right, then combine
    return quick_sort(left) + middle + quick_sort(right)


# Driver code
if __name__ == "__main__":
    arr = [10, 7, 8, 9, 1, 5]

    sorted_arr = quick_sort(arr)
    print("Original:", arr)
    print("Sorted:", sorted_arr)