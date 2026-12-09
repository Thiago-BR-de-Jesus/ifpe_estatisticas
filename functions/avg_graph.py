import plotly.graph_objects as go
import plotly.express as px
from functions.data import download_data

def media_grafico(ticker:str, dias:int) -> go.Figure:

    df = download_data(ticker)
    diasStr = str(dias)

    df['ME' + diasStr] = df['Close'].rolling(dias).mean()

    fig = px.line(
            df,
            x = 'Date',
            y = 'ME' + diasStr,
            title = f'{ticker} avg stock price from last ' + diasStr + ' days'
        )
    
    return fig