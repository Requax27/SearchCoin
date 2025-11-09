from pytrends.request import TrendReq

pytrends = TrendReq(hl='ko', tz=540)

keyword = input('키워드를 입력하세요... : ')
pytrends.build_payload(keyword, timeframe='today 3-m')

data = pytrends.interest_over_time()

print(data.head())