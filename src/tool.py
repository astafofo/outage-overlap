from typing import List, Tuple, Dict, Any

def solve(value: List[List[int]]) -> Dict[str, Any]:
    """
    Analyzes outage intervals to calculate total downtime, peak concurrency,
    and normalized merged time windows.
    """
    intervals = [i for i in value if i[0] < i[1]]
    if not intervals:
        return {"downtime": 0, "peak": 0, "windows": []}

    return {
        "downtime": _calculate_downtime(intervals),
        "peak": _calculate_peak(intervals),
        "windows": _merge_intervals(intervals)
    }

def _merge_intervals(intervals: List[List[int]]) -> List[List[int]]:
    """Merges overlapping or touching intervals."""
    if not intervals:
        return []
    
    sorted_ints = sorted(intervals)
    merged: List[List[int]] = []
    
    for current in sorted_ints:
        if not merged or current[0] > merged[-1][1]:
            merged.append(list(current))
        else:
            merged[-1][1] = max(merged[-1][1], current[1])
    return merged

def _calculate_downtime(intervals: List[List[int]]) -> int:
    """Calculates the total duration covered by at least one interval."""
    merged = _merge_intervals(intervals)
    return sum(end - start for start, end in merged)

def _calculate_peak(intervals: List[List[int]]) -> int:
    """
    Calculates maximum simultaneous incidents using the sweep-line algorithm.
    Touching endpoints do not count as overlap for peak calculations.
    """
    events: List[Tuple[int, int]] = []
    for start, end in intervals:
        events.append((start, 1))   # Start
        events.append((end, -1))    # End
    
    # Sort events by time. If times are equal, process end (-1) before start (1)
    # This ensures that [1, 2] and [2, 3] are not counted as overlapping at 2.
    events.sort(key=lambda x: (x[0], x[1]))
    
    max_peak = 0
    current_active = 0
    for _, type in events:
        current_active += type
        if current_active > max_peak:
            max_peak = current_active
    return max_peak
