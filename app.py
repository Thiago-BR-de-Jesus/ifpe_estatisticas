import streamlit as st
from functions.plot import plot_history

ticker = st.text_input('Enter the ticker:', value = 'AAPL')

st.title(f'Stock Price History for {ticker}')

fig = plot_history(ticker)

st.plotly_chart(fig)