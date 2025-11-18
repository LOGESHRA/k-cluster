import streamlit as st
import pandas as pd
import numpy as np
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score
import matplotlib.pyplot as plt

# ---------------------------------------------------
# STREAMLIT APP TITLE
# ---------------------------------------------------
st.title("K-Means Clustering on Penguin Dataset")
st.write("Upload your dataset and perform clustering with accuracy score.")
