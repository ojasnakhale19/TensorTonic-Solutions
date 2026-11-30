from collections import Counter
import numpy as np
import statistics

def mean_median_mode(x: list) -> dict:
    """
    Returns a dictionary with mean, median, and mode.
    """
    mean_val = statistics.mean(x)
    median_val = statistics.median(x)
    mode_val = statistics.mode(x)

    return {
        "mean":mean_val,
        "median":median_val,
        "mode":mode_val
    }
    pass