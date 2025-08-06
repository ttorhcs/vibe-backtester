import numpy as np

def calculate_sma(data: np.ndarray, period: int):
    """Simple Moving Average"""
    # the data must be 200 more than needed data bc it will be cutted from the beginning
    if len(data) < 200:
        raise ValueError(f"Data length {len(data)} is less than the required period {period}.")
    result = np.full(len(data), np.nan)
    for i in range(period - 1, len(data)):
        result[i] = np.mean(data[i - period + 1:i + 1])
        
    # cut the first 200 elements
    return result[200:]

def generate_crossover_signals_from_arrays(ind_1: np.ndarray, ind_2: np.ndarray) -> np.ndarray:
    """
    Generate crossover signals from two precomputed moving average arrays.

    Args:
        ind_1 (np.ndarray): Fast MA array.
        ind_2 (np.ndarray): Slow MA array.

    Returns:
        np.ndarray: Signal array of the same length (-1 for short, 1 for long, 0 otherwise).
    """
    if len(ind_1) != len(ind_2):
        raise ValueError("fast_ma and slow_ma must be the same length")

    signal = np.zeros(len(ind_1), dtype=int)

    crossover_up = (ind_1 > ind_2) & (np.roll(ind_1, 1) <= np.roll(ind_2, 1))
    crossover_down = (ind_1 < ind_2) & (np.roll(ind_1, 1) >= np.roll(ind_2, 1))

    # Avoid false signal at index 0 from roll
    crossover_up[0] = False
    crossover_down[0] = False

    signal[crossover_up] = 1
    signal[crossover_down] = -1

    return signal.astype(np.int8)

def evaluate_signal(opens: np.ndarray, closes: np.ndarray, signals: np.ndarray,) -> np.ndarray:
    """
    Vektorizált (FLIP) backtest példa:
    Csak olyan jelekkel működik, ahol a következő jel mindig ellentétes az előzővel.
    Például:
    signals:           [0, 1, -1, 0, 1, 0, -1]
    shifted_signals:   [0, 0, 1, -1, 0, 1, 0, -1]
    positions:         [0, 0, 1,  0, 0, 1, 1,  0]
    """

    # 1. számoljuk ki a hozamokat
    returns = (closes - opens) / opens

    # 2. a pozíció egy lépéssel a jel után lép érvénybe
    shifted_signals = np.roll(signals, 1)
    shifted_signals[0] = 0  # nincs pozíció az első gyertyán

    # 3. forward fill a nullákat
    position = shifted_signals.copy()
    mask = position != 0
    idx = np.where(mask, np.arange(len(position)), 0)
    np.maximum.accumulate(idx, out=idx)
    position = position[idx]

    # 4. hozam * pozíció = eredmény
    pnl = returns * position
    return pnl