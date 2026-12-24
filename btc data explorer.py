
import pandas as pd
import matplotlib.pyplot as plt
import ccxt
import mplfinance as mpf

#retrieve real data from a URL (JSON API or downloadable CSV). - not really retrieved from a library but my coin.py can also make the csv file so
exchange = ccxt.binance()
symbol ='BTCUSDT'
all_bars=[]
since = exchange.parse8601(input('enter date: (Ex. YYYY-MM-DD)\n')+'T00:00:00Z')
timeframe = input('timeframe: 1s,1m,3m,5m,15m,30m,1h,2h,4h,6h,8h,12h,1d,3d,1w,1M\n')


while True:
    bars=exchange.fetch_ohlcv(symbol,timeframe=timeframe,since=since,limit=1000)
    if not bars:
        break
    all_bars+=bars
    since = bars[-1][0]+1
#Extract and clean the data you need with Python.
df =pd.DataFrame(all_bars, columns =['timestamp','open','high','low','close','volume'])

df['timestamp'] = pd.to_datetime(df['timestamp'],unit = 'ms') 
df['avg b/highlow'] = (df['high']+df['low'])/2
df = df.set_index('timestamp')


pd.set_option('display.max_rows', None)  
pd.set_option('display.max_columns', None)
print(df)
additional_plots = mpf.make_addplot(df['avg b/highlow'], color = 'black')

mpf.plot(df,type='candle',volume = True, mav=(7),title = 'BTCUSDT', style = 'tradingview',addplot=additional_plots)
mpf.show()

#plots a gajillion things
