import datetime
from data import get_candles
from model import Timeframe
from logic import calculate_sma, generate_crossover_signals_from_arrays, evaluate_signal


if __name__ == "__main__":
    
    candles = get_candles(
        symbol="BTCUSDT",
        timeframe=Timeframe.H1,
        first=1000,
        end_time=datetime.datetime.now()
    )
    
    if not candles:
        print("No candles fetched. Check the .env file and ensure the GraphQL endpoint and user+pwd is set correctly.")
        exit(1)
    
    print(f"Fetched {len(candles)} candles for symbol {candles.symbol} on exchange {candles.exchange} with timeframe {candles.timeframe.name}.")
    
    # testing ma-s 
    opens = candles.get_opens()
    closes = candles.get_closes()
    
    fast_ma = calculate_sma(closes, period=10)
    slow_ma = calculate_sma(closes, period=20)
    
    signals = generate_crossover_signals_from_arrays(fast_ma, slow_ma)
    
    print("Fast MA:", fast_ma)
    print("Slow MA:", slow_ma)
    print("Signals:", signals)
    
    #cut closes and opens to the same length as signals
    closes = closes[len(closes) - len(signals):]
    opens = opens[len(opens) - len(signals):]
    
    balance = evaluate_signal(opens, closes, signals)
    print("Balance:", balance)