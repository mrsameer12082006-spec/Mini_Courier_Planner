"""Phase 2: stable merge sort for delivery priority."""


def parcel_key(parcel):
    # Earlier deadline first; higher priority breaks equal-deadline ties.
    return parcel.deadline, -parcel.priority


def merge_sort(parcels):
    if len(parcels) <= 1:
        return list(parcels)

    middle = len(parcels) // 2
    left = merge_sort(parcels[:middle])
    right = merge_sort(parcels[middle:])
    result = []
    i = j = 0

    while i < len(left) and j < len(right):
        if parcel_key(left[i]) <= parcel_key(right[j]):
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    return result + left[i:] + right[j:]
