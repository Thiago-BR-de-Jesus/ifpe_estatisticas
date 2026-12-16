from plotly.graph_objects import Figure
import plotly.express as px
from functions.data import download_data

def plot_average(ticker:str, days:int) -> Figure:
    """
    Plot average historical close data from Yahoo finance.

    Args:
        ticker (str): The ticker.
        days (int): The number of days for the moving average.
    """

    df = download_data(ticker)
    strDays = str(days)

    df['ME' + strDays] = df['Close'].rolling(days).mean()

    fig = px.line(
            df,
            x = 'Date',
            y = 'ME' + strDays,
            title = f'{ticker} average stock price from last ' + strDays + ' days'
        )
    
    return fig