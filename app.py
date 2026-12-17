import streamlit as st
from functions.plot_average import plot_average

ticker = st.sidebar.text_input('Enter the ticker:', value = 'AAPL')
days = st.sidebar.slider('Select the number of days for the moving average:', min_value = 7, max_value = 100, value = 7)

st.title(f'Average Stock Price History for {ticker} in the last {str(days)} days')

fig = plot_average(ticker, days)

st.plotly_chart(fig)