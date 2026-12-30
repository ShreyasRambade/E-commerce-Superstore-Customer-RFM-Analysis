# E-commerce Store Customer Segmentation & RFM Analytics

An end-to-end data science portfolio project that extracts customer transaction data from a normalized **MYSQL** relational database, using engine to connect python file to MYSQL. **RFM (Recency, Frequency, Monetary)** features, applies **K-Means clustering**, and deploys an interactive **Streamlit** dashboard.

## Project Architecture
1. **Relational database (MySQL):** In mySQL contains 4 linked tables for retails transaction data tables are, ('customers','products','orders','order_items') tables enforced by Primary and Foreign Keys.

2. **Automated ETL Pipeline (Python):** I built a python ingestion script ('import_data.py') using 'pandas' and 'sqlalchemy' to remove duplicates from master data also renaming columns name present in csv file according to database tables columns name.

3.**Feature Engineering (SQL):** Wrote SQL queries using common tables expressions ('CTEs'),'JOIN's, and 'DATEDIFF' aggregations to compute per-customer RFM metrics. SQL queries i was use in app.py.

4.**Machine Learning (Scikit-Learn):** Applied log-transformation ('np.log1p'),'StandardScaler', and **K-Means clustering** to segment 793 customers into 4 behavioral tiers.

5.**Interactive dashboard (Streamlit & Plotly):** I use them for built a web application featuring KPI cards, cluster scatter plot, revenue bar charts, dynamic filters for accessing particular customer segment or select all segment to see all customer and CSV export for downloading the data of customers.


## Customer Segments
* **VIP Champions:** Those customer are always interact with e-commerce store for purchasing.
* **Loyal Regulars:** Consistent buyers with solid spend.
* **At-Risk Buyers:** Previously active customers with rising recency.
* **One-Time / Low Spend:** Low order frequency and spend.

## Tech Stack
* **database:** MYSQL, SQLAlchemy, 'mysql-connector-python'
* **data analysis & ML:** Python, Pandas, Numpy, Scikit-learn
* **Visualization & deployment:** Streamlit, Plotly, Streamlit Community Cloud.

## How to Run Locally
1. Clone this repository and install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
2. Run `schema.sql` in MySQL Workbench, update your MySQL password in `import_data.py`, and load the data:
   ```bash
   python import_data.py
   ```
3. Launch the Streamlit dashboard:
   ```bash
   streamlit run app.py
   ```

* **Link of Streamlit app URL**
https://e-commerce-superstore-customer-rfm-analysis-zel3tpdesbw3qvawx4.streamlit.app