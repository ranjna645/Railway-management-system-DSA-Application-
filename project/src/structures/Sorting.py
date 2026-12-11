from typing import List, TypeVar, Callable
from .BinarySearchTree import TrainRecord

T = TypeVar('T')

def quick_sort(arr: List[T], compare: Callable[[T, T], int]) -> List[T]:
    if len(arr) <= 1:
        return list(arr)

    pivot = arr[len(arr) // 2]
    left: List[T] = []
    right: List[T] = []
    equal: List[T] = []

    for item in arr:
        c = compare(item, pivot)
        if c < 0:
            left.append(item)
        elif c > 0:
            right.append(item)
        else:
            equal.append(item)

    return quick_sort(left, compare) + equal + quick_sort(right, compare)

def insertion_sort(arr: List[T], compare: Callable[[T, T], int]) -> List[T]:
    result = list(arr)
    for i in range(1, len(result)):
        key = result[i]
        j = i - 1
        while j >= 0 and compare(result[j], key) > 0:
            result[j + 1] = result[j]
            j -= 1
        result[j + 1] = key
    return result

def sort_by_fare(a: TrainRecord, b: TrainRecord) -> int:
    if a.base_fare < b.base_fare:
        return -1
    elif a.base_fare > b.base_fare:
        return 1
    return 0

def sort_by_departure(a: TrainRecord, b: TrainRecord) -> int:
    if a.departure < b.departure:
        return -1
    elif a.departure > b.departure:
        return 1
    return 0

def sort_by_distance(a: TrainRecord, b: TrainRecord) -> int:
    if a.distance < b.distance:
        return -1
    elif a.distance > b.distance:
        return 1
    return 0
