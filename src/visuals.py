import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import io
import plotly.graph_objects as go

def show_header():
    st.markdown("""
    <div style='display:flex; align-items:center; gap:12px'>
      <img src="assets/logo.png" style="width:60px; height:60px; object-fit:contain"/>
      <div>
        <h1 style='margin:0'>AI Resume Analyzer</h1>
        <p style='margin:0; color:gray'>Analyze, compare & improve resumes with NLP</p>
      </div>
    </div>
    """, unsafe_allow_html=True)
    st.write("---")

def show_keyword_chart(kws, title="Keywords"):
    # kws: list of (kw, count)
    if not kws:
        st.write("No keywords found.")
        return
    df = pd.DataFrame(kws, columns=["keyword", "count"])
    df = df.sort_values("count", ascending=True)
    # horizontal bar chart with matplotlib
    fig, ax = plt.subplots(figsize=(5, max(2, len(df)*0.35)))
    ax.barh(df["keyword"], df["count"])
    ax.set_xlabel("count")
    ax.set_title(title)
    st.pyplot(fig)

def show_score_gauge(score: float):
    # Using Plotly gauge
    fig = go.Figure(go.Indicator(
        mode = "gauge+number",
        value = score*100,
        domain = {'x': [0, 1], 'y': [0, 1]},
        title = {'text': "Resume Match %"},
        gauge = {'axis': {'range': [0, 100]},
                 'bar': {'color': "darkblue"},
                 'steps' : [
                     {'range': [0, 40], 'color': "red"},
                     {'range': [40, 70], 'color': "yellow"},
                     {'range': [70, 100], 'color': "green"}]}
    ))
    fig.update_layout(height=250)
    st.plotly_chart(fig, use_container_width=True)
