"""
Week 0 warm-up 🔥  (do this before tasks.py)

Nine short functions to get your hands used to Python and NumPy.
Each one is only a few lines. Replace every `raise NotImplementedError` with your code.
Check your work any time with:   pytest week0 -k warmup

Stuck on syntax? Google it, there's no harm in googling. Every programmer does it daily. 🙂
"""

import numpy as np


# ====================== Part A: plain Python ======================

def total_cost(trades):
    """`trades` is a list of (price, qty) tuples. Return the total amount spent.

    Example: total_cost([(100, 2), (101.5, 4)]) -> 606.0
             total_cost([]) -> 0
    Hint: loop over the list and unpack each tuple:  for price, qty in trades:
    """
    # TODO
    ans = 0
    for price, qty in trades:
        ans+=price*qty
    return ans


def count_sides(orders):
    """`orders` is a list of dicts like {"side": "buy", "qty": 5}.
    Return the total quantity on each side as a dict. Always include both keys.

    Example: count_sides([{"side": "buy", "qty": 5},
                          {"side": "sell", "qty": 2},
                          {"side": "buy", "qty": 1}])  -> {"buy": 6, "sell": 2}
             count_sides([]) -> {"buy": 0, "sell": 0}
    """
    # TODO
    ans = {"buy":0, "sell":0}
    for order in orders:
        ans[order["side"]]+=order["qty"]
    return ans


def best_quotes(bids, asks):
    """`bids` and `asks` are lists of prices people have quoted.
    Return (best bid, best ask): the HIGHEST bid and the LOWEST ask.
    If a list is empty, use None for that side.

    Example: best_quotes([99, 100, 98], [102, 101, 103]) -> (100, 101)
             best_quotes([], [101]) -> (None, 101)
    """
    # TODO
    try:
        best_bid = max(bids)
    except ValueError:
        best_bid = None
    try:
        best_ask = min(asks)
    except ValueError:
        best_ask = None
    return (best_bid, best_ask)


def clean_prices(raw):
    """`raw` is a list of strings from a messy data file. Some aren't numbers.
    Return a list of floats, skipping anything that can't be turned into a number.
    Keep the original order.

    Example: clean_prices(["101.5", "", "N/A", "99"]) -> [101.5, 99.0]
    Hint: float("N/A") raises a ValueError. Look up try / except.
    """
    # TODO
    result = []
    for x in raw:
        try:
            y = float(x)
            result.append(y)
        except ValueError:
            continue
    return result


# ====================== Part B: NumPy (no loops!) ======================
# In every function below, the input is a NumPy array.
# Try to solve each one without a for loop: use slicing and array maths.

def returns(prices):
    """Return the fractional change from each price to the next.
    For prices of length n, the answer has length n - 1.

    Example: returns(np.array([100, 110, 99])) -> array([0.1, -0.1])
             (0.1 means +10%)
    Hint: prices[1:] and prices[:-1] are the array shifted by one.
    """
    # TODO
    result = (prices[1:]-prices[:-1])/prices[:-1]
    return result

def moving_average(prices, window):
    """Return the average of every `window` consecutive prices.
    For prices of length n, the answer has length n - window + 1.

    Example: moving_average(np.array([1, 2, 3, 4, 5]), 3) -> array([2., 3., 4.])
    Hint: np.cumsum helps, or look up np.convolve. A loop is fine here if you're stuck.
    """
    # TODO
    return np.convolve(prices, np.ones(window)/window, mode="valid")

def big_moves(prices, threshold):
    """Return the indexes i where the price jumped by MORE than `threshold`
    (up or down) compared with the price just before it, prices[i - 1].

    Example: big_moves(np.array([100, 101, 105, 104, 98]), 2) -> array([2, 4])
    Hint: np.diff, np.abs, then a boolean mask with np.where. Mind the off-by-one!
    """
    # TODO
    return np.where(np.abs(np.diff(prices)) > threshold)[0] + 1

def normalize(x):
    """Subtract the mean and divide by the standard deviation (use np.std).
    The result has mean 0 and standard deviation 1.

    Example: normalize(np.array([1, 2, 3])) -> array([-1.2247, 0., 1.2247])
    """
    # TODO
    return (x-np.mean(x))/np.std(x)

def max_drawdown(pnl):
    """Return the biggest fall from a previous peak, as a positive number.
    Traders use this to judge how painful a strategy is. It's back in Week 2!

    Example: max_drawdown(np.array([0, 5, 2, 8, 3, 6])) -> 5   (fell from 8 to 3)
             max_drawdown(np.array([1, 2, 3])) -> 0            (never fell)
    Hint: np.maximum.accumulate(pnl) gives the highest value seen so far at each step.
    """
    # TODO
    return np.max(np.maximum.accumulate(pnl)-pnl)