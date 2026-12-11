def bubble_sort(values):
    result = list(values)
    for end in range(len(result) - 1, 0, -1):
        changed = False
        for i in range(end):
            if result[i] > result[i + 1]:
                result[i], result[i + 1] = result[i + 1], result[i]
                changed = True
        if not changed:
            break
    return result


def quick_sort(values):
    result = list(values)
    stack = [(0, len(result) - 1)]
    while stack:
        lo, hi = stack.pop()
        if lo >= hi:
            continue
        pivot = result[(lo + hi) // 2]
        left, i, right = lo, lo, hi
        while i <= right:
            if result[i] < pivot:
                result[left], result[i] = result[i], result[left]
                left += 1
                i += 1
            elif result[i] > pivot:
                result[right], result[i] = result[i], result[right]
                right -= 1
            else:
                i += 1
        stack.extend([(lo, left - 1), (right + 1, hi)])
    return result
