import ccxt
import pandas as pd
import mplfinance as mpf

def time_parse(x):
    x = int(pd.Timestamp(x,tz ='UTC').timestamp()*1000)
    return x
    
#exchange
print("This is the list of different exchanges you could access:\n")
print(ccxt.exchanges)
exchange_name = input('Enter the ccxt exchange you would like to use: ')
while exchange_name not in ccxt.exchanges:
    exchange_name = input(f'{exchange_name} not a ccxt exchange\ntry again: ')
#symbols
print(f'here are the symbols in {exchange_name}')
exchange = getattr(ccxt,exchange_name)()
exchange.load_markets()
print(exchange.symbols)
symbol = input('Enter the symbol you would like to view:')
start = input("Enter the date you would like the data points to start from: ") 
end = input("Enter the date you would like the data points to end at (or enter T for today's date): ")

timeframe = input('Enter the timeframe you would like each candle to be: ')
def tf_parse(x):
    time_parse = {
        '1s':1000,
        '1m':60*1000,
        '3m':3*60*1000,
        '5m':5*60*1000,
        '15m':15*60*1000,
        '30m':30*60*1000,
        '1h':60*60*1000,
        '2h':2*60*60*1000,
        '4h':4*60*60*1000,
        '6h':6*60*60*1000,
        '8h':8*60*60*1000,
        '12h':12*60*60*1000,
        '1d':24*60*60*1000,
        '3d':3*24*60*60*1000,
        '1w':7*24*60*60*1000,
        '1M':30*24*60*60*1000
        } 
    return time_parse[x]


if 'T' in end:
    end = exchange.milliseconds()
else:
    end = time_parse(end)
limit = (time_parse(end) - time_parse(start)//tf_parse(timeframe))

date_start = pd.to_datetime(time_parse(start), unit = 'ms')
date_end = pd.to_datetime(time_parse(end), unit = 'ms')

all_bars=[]
while True:
    bars = exchange.fetch_ohlcv(symbol,timeframe = timeframe,since =time_parse(start), limit =1000)
    if not bars:
        break
    all_bars+=[b for b in bars if b[0]>end]
    start = bars[-1][0]+1
    
    


df =pd.DataFrame(all_bars, columns =['timestamp','open','high','low','close','volume'])
df['timestamp'] = pd.to_datetime(df['timestamp'],unit = 'ms') 
df = df.set_index('timestamp')

pd.set_option('display.max_rows', None)  
pd.set_option('display.max_columns', None)

print(df)

df['avg b/highlow'] = (df['high']+df['low'])/2
additional_plots = mpf.make_addplot(df['avg b/highlow'], color = 'black')

mpf.plot(df,type='candle',volume = True, mav=(7),title = 'BTCUSDT', style = 'tradingview',addplot=additional_plots)
mpf.show()







'''
exchange = ccxt.binance()
symbol = 'BTCUSDT'
start = exchange.parse8601(input("input start date\nlike this: 2025-01-01\n")+"T00:00:00Z")#input date, turn it into parse
timeframe = input('timeframe: 1s,1m,3m,5m,15m,30m,1h,2h,4h,6h,8h,12h,1d,3d,1w,1M\n')#input timeframe, keep it as str
today = (exchange.milliseconds())
print(pd.to_datetime(today,unit='ms'))
time_parse ={ #convert timeframe into parse/ms
    '1s':1000,
    '1m':60*1000,
    '3m':3*60*1000,
    '5m':5*60*1000,
    '15m':15*60*1000,
    '30m':30*60*1000,
    '1h':60*60*1000,
    '2h':2*60*60*1000,
    '4h':4*60*60*1000,
    '6h':6*60*60*1000,
    '8h':8*60*60*1000,
    '12h':12*60*60*1000,
    '1d':24*60*60*1000,
    '3d':3*24*60*60*1000,
    '1w':7*24*60*60*1000,
    '1M':30*24*60*60*1000
    } 
end = input('input end date\nlike this: 2025-01-02\nor enter T for today')#end = any day
if 'T' in end:#today
    end = (today-start)//time_parse[timeframe]#number of candles
else:# if t not in end = not today's date
    end = exchange.parse8601(end+'T00:00:00Z')
    end = (end-start)//time_parse[timeframe]#number of candles
date_start = pd.to_datetime(start,unit ='ms')# makes it a normal time thing
date_end = pd.to_datetime(today,unit ='ms')# makes it a normal time thing
print(f'From {date_start} to {date_end}')#prints timestamps



all_bars=[]
while True:
    bars=exchange.fetch_ohlcv(symbol,timeframe=timeframe,since=start,limit=end)
    if not bars:
        break
    all_bars += [b for b in bars if b[0] < end]
    start = bars[-1][0] + 1


df =pd.DataFrame(all_bars, columns =['timestamp','open','high','low','close','volume'])
#df = df.drop('open',axis=1).drop('high',axis=1).drop('low',axis=1)
df['timestamp'] = pd.to_datetime(df['timestamp'],unit = 'ms') 
df = df.set_index('timestamp')
pd.set_option('display.max_rows', None)  
pd.set_option('display.max_columns', None)
print(df)
df['avg b/highlow'] = (df['high']+df['low'])/2
additional_plots = mpf.make_addplot(df['avg b/highlow'], color = 'black')

mpf.plot(df,type='candle',volume = True, mav=(7),title = 'BTCUSDT', style = 'tradingview',addplot=additional_plots)
mpf.show()





'''

'''
df = df.drop('open',axis=1).drop('high',axis=1).drop('low',axis=1)


df['rolling avg']= df['close'].rolling(window=7).mean()
df = df.set_index('timestamp')

plt.plot(df.index,df['close'],color = 'red', linewidth = 0.3)
plt.plot(df.index, df['rolling avg'],color = 'blue', linewidth = 0.5)

plt.show()

'''
