import yfinance as yf
import pandas as pd

def test_yfinance():
    for symbol in ["AAPL", "MSFT"]:
        print (">>", symbol, end = " ... ")
        ticker = yf.Ticker(symbol)
        hist = ticker.history(period="1mo")

        print (hist)

def test_yfinance_index():
    for symbol in ["SPX"]:
        print (">>", symbol, end = " ... ")
        ticker = yf.Ticker(symbol)
        #hist = ticker.history(period="1mo")
        
        print (hist)


def test_get_spx_index_data():
    # Get the current SP components, and get a tickers list

    url = "https://en.wikipedia.org/wiki/List_of_S%26P_500_companies"

    #response = requests.get(url)
    #html_content = response.content
    #cleaner = Cleaner()
    #cleaned_html = cleaner.clean_html(html_content)

    #sp_assets = pd.read_html(cleaned_html)[0]
    sp_assets = pd.read_html(url)[0]
    assets = sp_assets['Symbol'].str.replace('.', '-').tolist()
    sectors = sp_assets['GICS Sector'].str.replace('.', '-').tolist()
    sub_sectors = sp_assets['GICS Sub-Industry'].str.replace('.', '-').tolist()
    print ("asset", assets)
    return (assets, sectors, sub_sectors)

if __name__ == "__main__":
    test_yfinance()
    result = test_get_spx_index_data()