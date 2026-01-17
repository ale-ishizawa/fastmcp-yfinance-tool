from fastmcp import FastMCP
import yfinance as yf

mcp = FastMCP('yfinance MCP Server')

@mcp.tool
def get_current_stock_price(ticker: str) -> float:
  '''Get the current stock price for a given ticker symbol
  '''
  data = yf.Ticker(ticker)
  return data.fast_info.get('lastPrice')

@mcp.tool
def get_history_stock_price(ticker: str, period: str) -> dict:
  '''Get the historical stock prices for a given ticker symbol and period
  period: str
          | Valid periods: 1d,5d,1mo,3mo,6mo,1y,2y,5y,10y,ytd,max
          | Default: 1mo
          | Can combine with start/end e.g. end = start + period
  '''
  data = yf.Ticker(ticker)
  return data.history(period=period).to_dict()

@mcp.tool
def get_company_info(ticker: str) -> dict:
  '''Get the company information for a given ticker symbol
  '''
  data = yf.Ticker(ticker)
  return data.info

if __name__ == '__main__':
    mcp.run()