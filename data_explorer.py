import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.title("📊 Data Explorer App")

# Upload file
file = st.file_uploader("Upload CSV file", type=["csv"])

if file is not None:
    df = pd.read_csv(file)

    st.write("### Dataset Preview")
    st.write(df.head())

    # Select numeric column
    numeric_cols = df.select_dtypes(include=['int64', 'float64']).columns
    column = st.selectbox("Select a numeric column", numeric_cols)

    if column:
        st.write(f"### Statistics for {column}")

        mean = df[column].mean()
        median = df[column].median()
        minimum = df[column].min()
        maximum = df[column].max()
        std = df[column].std()

        st.write("Mean:", mean)
        st.write("Median:", median)
        st.write("Min:", minimum)
        st.write("Max:", maximum)
        st.write("Standard Deviation:", std)

        # Histogram
        st.write("### Histogram")
        fig, ax = plt.subplots()
        ax.hist(df[column])
        st.pyplot(fig)