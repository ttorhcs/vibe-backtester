import os
from dotenv import load_dotenv
import requests
import base64
import datetime
from typing import List, Dict

from model import Candle, CandleSerie, Timeframe


def _get_auth_headers() -> Dict[str, str]:
    """
    Build HTTP headers with Basic Authentication for GraphQL.
    """
    
    # get the credentials from environment variables or configuration
    if not os.getenv("GRAPHQL_USER") or not os.getenv("GRAPHQL_PASS"):
        load_dotenv()
    
    GRAPHQL_USER = os.getenv("GRAPHQL_USER")
    GRAPHQL_PASS = os.getenv("GRAPHQL_PASS")
    
    if GRAPHQL_USER and GRAPHQL_PASS:
        token = f"{GRAPHQL_USER}:{GRAPHQL_PASS}"
        encoded = base64.b64encode(token.encode("utf-8")).decode("utf-8")
        return {
            "Authorization": f"Basic {encoded}",
            "Content-Type": "application/json"
        }
    else:
        return {"Content-Type": "application/json"}


def get_candles(symbol: str, first: int, timeframe: Timeframe, end_time: datetime.datetime) -> CandleSerie:
    """
    Fetch candle data from an authenticated GraphQL server.

    Args:
        symbol (str): Asset symbol (e.g., 'BTCUSD').
        last (int): Number of candles to fetch.
        timeframe (str): Timeframe (e.g., 'Minute', 'Hour').
        end_time (datetime): End time for candle query.

    Returns:
        List of dicts containing OHLCV candle data.
    """
    
    # fn_name = f"allCandle{timeframe}S"
    fn_name = f"allCandle{timeframe}S"

    query = f"""
    query allCandle($symbol: String = "", $first: Int = 10, $endDate: Datetime = "") {{
      {fn_name}(
        orderBy: INTERVAL_TO_DESC
        first: $first
        filter: {{symbol: {{equalTo: $symbol}}, intervalTo: {{lessThanOrEqualTo: $endDate}}}}
      ) {{
        nodes {{
          exchange
          symbol
          timeframe
          intervalFrom
          intervalTo
          open
          high
          low
          close
          tradesCount
          volume
          isFinal
        }}
      }}
    }}
    """

    #print(query)

    variables = {
        "symbol": symbol,
        "first": first,
        "endDate": end_time.isoformat()
    }

    headers = _get_auth_headers()

    GRAPHQL_ENDPOINT = os.getenv("GRAPHQL_ENDPOINT")
    
    response = requests.post(
        GRAPHQL_ENDPOINT,
        json={"query": query, "variables": variables},
        headers=headers
    )

    result = response.json()

    if "errors" in result:
        raise RuntimeError(f"GraphQL error: {result['errors']}")

    try:
        candles = result["data"][fn_name]["nodes"]
        candles = list(reversed(candles))  # oldest to newest
        
        candle_objects = [
            Candle.from_gql_source(candle) for candle in candles
        ]
        
        exchange = candles[0]["exchange"] if candles else "Binance"
        timeframe = Timeframe.from_string(candles[0]["timeframe"] if candles else "H1")
        symbol = candles[0]["symbol"] if candles else "BTC-USDT"
        
        return CandleSerie(candle_objects, exchange=exchange, timeframe=timeframe, symbol=symbol)
    except KeyError as e:
        raise RuntimeError(f"Unexpected GraphQL response: missing key {e}")