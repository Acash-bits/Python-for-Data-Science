# Creating pandas dataframe

import yfinance as yf

tkr = yf.Ticker('ANT')
hist = tkr.history(period='5d')
hist = hist.drop("Dividends", axis = 1)
hist = hist.drop('Stock Splits', axis = 1)
hist = hist.reset_index()

hist.index.name = 'Date'
# using date as index
hist = hist.set_index('Date')

print(hist)