import streamlit as st
import pandas as pd
import numpy as np
from sqlalchemy import create_engine
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
import plotly.express as px

st.set_page_config(page_title="Superstore RFM Segmentation",layout="wide")
st.title("Superstore Customer Segmentation (RFM Analysis)")

@st.cache_data
def load_rfm_data():
    try:
        engine=create_engine("mysql+mysqlconnector://root:your_password@localhost:3306/Ecommercestore")
        query = """
        WITH max_date AS (
            SELECT MAX(order_date) AS dataset_end_date FROM orders
        )
        SELECT 
            c.customer_id,
            c.customer_name,
            c.Segment AS customer_type,
            DATEDIFF((SELECT dataset_end_date FROM max_date), MAX(o.order_date)) AS recency,
            COUNT(DISTINCT o.order_id) AS frequency,
            ROUND(SUM(oi.sales),2) AS monetary
        FROM customers c
        JOIN orders o ON c.customer_id=o.customer_id
        JOIN order_items oi ON o.order_id = oi.order_id
        GROUP BY c.customer_id, c.customer_name, c.Segment;
        """
        return pd.read_sql(query,con=engine)
    except Exception:
        df=pd.reav_csv("Sample - Superstore.csv",encoding="latin1")
        df["Order Date"]=pd.to_datetime(df["Order Date"])
        max_date=df["Order Date"].max()

        rfm_csv = df.groupby(["Customer ID","Customer Name","Segment"]).agg(
            recency=("Order Date", lambda x: (max_date - x.max()).days),
            frequency=("Order ID","nunique"),
            monetary=("Sales","sum")
        ).reset_index()

        rfm_csv.columns = ["customer_id","customer_name","customer_type","recency","frequency","monetary"]
        rfm_csv["monetary"]=rfm_csv["monetary"].round(2)
        return rfm_csv



rfm=load_rfm_data()

rfm_log=np.log1p(rfm[["recency","frequency","monetary"]])
scaler=StandardScaler()
rfm_scaled=scaler.fit_transform(rfm_log)

Kmeans = KMeans(n_clusters=4,random_state=42,n_init=10)
rfm["Cluster"]=Kmeans.fit_predict(rfm_scaled)

cluster_order = rfm.groupby("Cluster")["monetary"].mean().sort_values(ascending=False).index
label_map = {
    cluster_order[0]: "VIP Champions",
    cluster_order[1]: "Loyal Regulars",
    cluster_order[2]: "At-Risk Buyers",
    cluster_order[3]: "One-Time / Spend"

}
rfm["Segment"] = rfm["Cluster"].map(label_map)


st.sidebar.header("Filter Customers")
selected_segments = st.sidebar.multiselect(
    "Select Customer Segments:",
    options=rfm["Segment"].unique(),
    default=rfm["Segment"].unique()
)
filtered_df = rfm[rfm["Segment"].isin(selected_segments)]


col1,col2,col3,col4 = st.columns(4)
col1.metric("Total Customers",f"{len(filtered_df):,}")
col2.metric("Total Revenue", f"${filtered_df['monetary'].sum():,.2f}")
col3.metric("Average Recency (days)", f"{filtered_df['recency'].mean():.0f} days")
col4.metric("Average Orders / Customer", f"{filtered_df['frequency'].mean():.1f}")

st.divider()

chart_col1,chart_col2 = st.columns(2)

with chart_col1:
    st.subheader("Recency vs. Monetary Value by Segment")
    fig_scatter = px.scatter(
        filtered_df,x="recency",y="monetary",color="Segment",
        hover_data=["customer_name","frequency"],
        labels={"recency":"Recency (days since last order)","monetary":"Total Spend($)"}

    )
    st.plotly_chart(fig_scatter,use_container_width=True)

with chart_col2:
    st.subheader("Revenue Contribution by Segment")
    seg_summary = filtered_df.groupby("Segment", as_index=False)["monetary"].sum()
    fig_bar = px.bar(
        seg_summary, x="Segment", y="monetary", color="Segment",
        text_auto=".2s", labels={"monetary":"Total Revenue ($)"}

    )
    st.plotly_chart(fig_bar,use_container_width=True)


st.subheader("Segment Behavior Summary")
summary_table=rfm.groupby("Segment").agg(
    Customers=("customer_id","count"),
    Average_Recency_days=("recency","mean"),
    Average_Frequency=("frequency","mean"),
    Average_Spend=("monetary","mean"),
    Total_Revenue=("monetary","sum")
).round(1).reset_index()
st.dataframe(summary_table,use_container_width=True)

st.subheader("Key Business Insights & Recommendations")
st.markdown("""
* **VIP Champions:** Highest spenders and frequent buyers. *Action:* Offer early access to new products and loyalty rewards instead of margin-cutting discounts.
* **Loyal Regulars:** Consistent buyers with solid spend. *Action:* Recommend complementary products (cross-selling) to move them into the VIP tier.
* **At-Risk Buyers:** Previously active buyers whose recency has climbed. *Action:* Trigger automated win-back emails with a limited-time 10% coupon.
* **One-Time / Low Spend:** Low order frequency and spend. *Action:* Nurture with onboarding campaigns and seasonal sale alerts.
""")

st.subheader("Export Target Customer List")
st.dataframe(filtered_df[["customer_id","customer_name","customer_type","Segment","recency","frequency","monetary"]],use_container_width=True)
csv=filtered_df.to_csv(index=False).encode("utf-8")
st.download_button("download filtered customers(CSV)",data=csv,file_name="segmented_customers.csv",mime="text/csv")

