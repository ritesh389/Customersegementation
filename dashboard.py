import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler
from sklearn.impute import SimpleImputer

st.set_page_config(page_title="Customer Segmentation Dashboard", layout="wide")

st.title("🛍️ Customer Segmentation Dashboard")
st.markdown("Analyze customer segments and discover actionable business insights.")

st.sidebar.header("Data Upload")
uploaded_file = st.sidebar.file_uploader("Upload Dataset (CSV)", type=["csv"])

if uploaded_file is None:
    st.info("⚠️ Please upload a dataset (CSV) to view the dashboard.")
else:
    df = pd.read_csv(uploaded_file)
    
    if 'Segment' not in df.columns:
        st.info("⚠️ 'Segment' column not found. Performing automatic customer segmentation using KMeans...")
        if 'annual_income' in df.columns and 'spending_score' in df.columns:
            features = df[['annual_income', 'spending_score']]
            imputer = SimpleImputer(strategy='median')
            features_imputed = imputer.fit_transform(features)
            scaler = StandardScaler()
            features_scaled = scaler.fit_transform(features_imputed)
            
            kmeans = KMeans(n_clusters=4, random_state=42, n_init=10)
            clusters = kmeans.fit_predict(features_scaled)
            
            centroids = scaler.inverse_transform(kmeans.cluster_centers_)
            segment_names = {}
            for i, center in enumerate(centroids):
                inc, spend = center[0], center[1]
                if inc >= df['annual_income'].median() and spend >= df['spending_score'].median():
                    segment_names[i] = "Loyal High Spenders"
                elif inc >= df['annual_income'].median() and spend < df['spending_score'].median():
                    segment_names[i] = "Careful Spenders"
                elif inc < df['annual_income'].median() and spend >= df['spending_score'].median():
                    segment_names[i] = "Bargain Hunters"
                else:
                    segment_names[i] = "Conservative Spenders"
            
            df['Segment'] = [segment_names[c] for c in clusters]
            st.success("Segmentation completed successfully!")
        else:
            st.error("⚠️ Dataset must contain 'annual_income' and 'spending_score' columns for automatic segmentation.")
            st.stop()
            
    if True:
        st.sidebar.header("Filters")
        segments = df['Segment'].dropna().unique().tolist()
        selected_segments = st.sidebar.multiselect("Select Segments", segments, default=segments)
        
        if not selected_segments:
            st.info("Please select at least one segment to view data.")
        else:
            filtered_df = df[df['Segment'].isin(selected_segments)]
            
            # Top level metrics
            col1, col2, col3, col4 = st.columns(4)
            col1.metric("Total Customers", f"{len(filtered_df)}")
            col2.metric("Avg Age", f"{filtered_df['Age'].mean():.1f}")
            col3.metric("Avg Income", f"${filtered_df['annual_income'].mean():,.0f}")
            col4.metric("Avg Spend Score", f"{filtered_df['spending_score'].mean():.1f}")
            
            st.markdown("---")
            
            # Visualizations
            col_chart1, col_chart2 = st.columns(2)
            
            with col_chart1:
                st.subheader("Income vs Spending Score")
                fig, ax = plt.subplots(figsize=(8, 6))
                sns.scatterplot(x='annual_income', y='spending_score', hue='Segment', style='Segment', 
                                palette='Set1', data=filtered_df, s=100, ax=ax)
                st.pyplot(fig)
                
            with col_chart2:
                st.subheader("Segment Distribution")
                fig2, ax2 = plt.subplots(figsize=(8, 6))
                segment_counts = filtered_df['Segment'].value_counts()
                sns.barplot(x=segment_counts.index, y=segment_counts.values, palette='viridis', ax=ax2)
                ax2.set_xticklabels(ax2.get_xticklabels(), rotation=45)
                st.pyplot(fig2)
                
            st.markdown("---")
            
            st.subheader("Customer Data Explorer")
            st.dataframe(filtered_df[['CustomerID', 'Age', 'Gender', 'Region', 'annual_income', 'spending_score', 'Purchase_Frequency', 'Segment']])
