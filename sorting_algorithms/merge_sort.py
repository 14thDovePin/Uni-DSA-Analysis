def merge_sort(arr):
    """
    Sort an array using Merge Sort algorithm.

    Args:
        arr: List of elements to sort

    Returns:
        List: Sorted array
    """
    # Base case: array with 0 or 1 element is already sorted
    if len(arr) <= 1:
        return arr

    # Find the middle point
    mid = len(arr) // 2

    # Divide the array into two halves
    left_half = arr[:mid]
    right_half = arr[mid:]

    # Recursively sort both halves
    left_sorted = merge_sort(left_half)
    right_sorted = merge_sort(right_half)

    # Merge the sorted halves
    return _merge(left_sorted, right_sorted)


def _merge(left, right):
    """
    Merge two sorted arrays into one sorted array.

    Args:
        left: First sorted array
        right: Second sorted array

    Returns:
        List: Merged sorted array
    """
    result = []
    i = 0
    j = 0

    # Merge elements from both arrays in sorted order
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    # Add remaining elements from left array
    while i < len(left):
        result.append(left[i])
        i += 1

    # Add remaining elements from right array
    while j < len(right):
        result.append(right[j])
        j += 1

    return result


# Driver code
if __name__ == "__main__":
    arr = [38, 27, 43, 10]

    sorted_arr = merge_sort(arr)
    print("Original:", arr)
    print("Sorted:", sorted_arr)