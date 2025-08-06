

import datetime
from enum import Enum
from typing import List
import numpy as np
from operator import attrgetter

class Timeframe(Enum):
    M1 = 1
    M5 = 5
    M15 = 15
    M30 = 30
    H1 = 60
    H4 = 240
    D1 = 1440
    W1 = 10080
    MN1 = 43200

    @property
    def minutes(self) -> int:
        return self.value
    
    # Convert the enum to a string representation
    def __str__(self) -> str:
        return self.name

    def from_string(timeframe_str: str) -> "Timeframe":
        """Convert a string to a Timeframe enum."""
        try:
            return Timeframe[timeframe_str.upper()]
        except KeyError:
            raise ValueError(f"Invalid timeframe: {timeframe_str}. Must be one of {[t.name for t in Timeframe]}")


class Candle:
    def __init__(
            self,
            interval_from: datetime,
            open: float,
            high: float,
            low: float,
            close: float,
            volume: float,
            trades_count: int
    ):
        self.interval_from = interval_from
        self.open = open
        self.high = high
        self.low = low
        self.close = close
        self.volume = volume
        self.trades_count = trades_count
        
    @staticmethod
    def from_gql_source(source: dict) -> 'Candle':
            # Convert ISO format datetime strings to Unix timestamps
        def iso_to_timestamp(iso_str):
            dt = datetime.datetime.fromisoformat(iso_str.replace('Z', '+00:00'))
            return int(dt.timestamp())
        return Candle(
            interval_from=iso_to_timestamp(source["intervalFrom"]),
            open=source["open"],
            high=source["high"],
            low=source["low"],
            close=source["close"],
            volume=source["volume"],
            trades_count=source["tradesCount"]
        )

class CandleSerie:
    def __init__(
            self,
            candles: List[Candle],
            exchange: str = None,
            timeframe: Timeframe = None,
            symbol: str = None

        ):
        self.candles = candles
        self.exchange = exchange,
        self.timeframe = timeframe
        self.symbol = symbol


    def __getitem__(self, index: int) -> Candle:
        return self.candles[index]

    def __len__(self) -> int:
        return len(self.candles)

    def get_interval_froms(self) -> np.ndarray:
        return np.array(list(map(attrgetter("interval_from"), self.candles)))

    def get_opens(self) -> np.ndarray:
        return np.array(list(map(attrgetter("open"), self.candles)))

    def get_highs(self) -> np.ndarray:
        return np.array(list(map(attrgetter("high"), self.candles)))
    
    def get_lows(self) -> np.ndarray:
        return np.array(list(map(attrgetter("low"), self.candles)))

    def get_closes(self) -> np.ndarray:
        return np.array(list(map(attrgetter("close"), self.candles)))
    
    def get_volumes(self) -> np.ndarray:
        return np.array(list(map(attrgetter("volume"), self.candles)))
    
    def get_trades_counts(self) -> np.ndarray:
        return np.array(list(map(attrgetter("trades_count"), self.candles)))
    
    
