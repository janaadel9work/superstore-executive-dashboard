
from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st


# ==========================================
# 1. PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="Superstore Executive Dashboard",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ==========================================
# 2. DATA LOADING
# ==========================================

BASE_DIR = Path(__file__).resolve().parent
DATA_PATH = BASE_DIR / "data" / "Sample - Superstore.csv"


@st.cache_data
def load_data():
    data = pd.read_csv(DATA_PATH, encoding="cp1252")

    data["Order Date"] = pd.to_datetime(
        data["Order Date"], format="%m/%d/%Y"
    )

    data["Ship Date"] = pd.to_datetime(
        data["Ship Date"], format="%m/%d/%Y"
    )

    # Additional analytical columns
    data["Order Year"] = data["Order Date"].dt.year
    data["Order Month"] = data["Order Date"].dt.month
    data["Order Quarter"] = data["Order Date"].dt.quarter
    data["Shipping Days"] = (
        data["Ship Date"] - data["Order Date"]
    ).dt.days

    data["Profit Margin"] = (
        data["Profit"] / data["Sales"] * 100
    )

    return data


df = load_data()


# ==========================================
# 3. SIDEBAR FILTERS AND TARGETS
# ==========================================

st.sidebar.title("Dashboard Controls")
st.sidebar.caption("Use these filters to explore the dataset.")

selected_regions = st.sidebar.multiselect(
    "Region",
    options=sorted(df["Region"].unique()),
    default=sorted(df["Region"].unique())
)

selected_categories = st.sidebar.multiselect(
    "Product Category",
    options=sorted(df["Category"].unique()),
    default=sorted(df["Category"].unique())
)

selected_segments = st.sidebar.multiselect(
    "Customer Segment",
    options=sorted(df["Segment"].unique()),
    default=sorted(df["Segment"].unique())
)

selected_years = st.sidebar.multiselect(
    "Order Year",
    options=sorted(df["Order Year"].unique()),
    default=sorted(df["Order Year"].unique())
)

min_date = df["Order Date"].min().date()
max_date = df["Order Date"].max().date()

selected_dates = st.sidebar.date_input(
    "Order Date Range",
    value=(min_date, max_date),
    min_value=min_date,
    max_value=max_date
)

st.sidebar.divider()
st.sidebar.subheader("KPI Targets")
st.sidebar.caption("Illustrative targets. You can adjust them.")

sales_target = st.sidebar.number_input(
    "Sales Target ($)",
    min_value=0.0,
    value=2500000.0,
    step=50000.0
)

profit_target = st.sidebar.number_input(
    "Profit Target ($)",
    min_value=0.0,
    value=300000.0,
    step=10000.0
)

orders_target = st.sidebar.number_input(
    "Orders Target",
    min_value=0,
    value=5200,
    step=100
)

margin_target = st.sidebar.number_input(
    "Profit Margin Target (%)",
    min_value=0.0,
    value=13.0,
    step=0.5
)


# ==========================================
# 4. FILTER THE DATA
# ==========================================

filtered_df = df[
    (df["Region"].isin(selected_regions))
    & (df["Category"].isin(selected_categories))
    & (df["Segment"].isin(selected_segments))
    & (df["Order Year"].isin(selected_years))
].copy()

# Apply date range when both dates are selected
if isinstance(selected_dates, (tuple, list)) and len(selected_dates) == 2:
    start_date, end_date = selected_dates

    filtered_df = filtered_df[
        (filtered_df["Order Date"] >= pd.Timestamp(start_date))
        & (filtered_df["Order Date"] < (
            pd.Timestamp(end_date) + pd.Timedelta(days=1)
        ))
    ]


# ==========================================
# 5. DASHBOARD HEADER
# ==========================================

st.title("📊 Superstore Executive Dashboard")

st.write(
    "Business Intelligence and Sales Performance Analysis"
)

st.caption(
    "Explore sales, profitability, product categories, "
    "regional performance, and customer segments."
)

st.divider()


# ==========================================
# 6. EMPTY FILTER HANDLING
# ==========================================

if filtered_df.empty:

    st.warning(
        "No records match your current filters. "
        "Please select at least one region, category, segment, "
        "year, and a valid date range."
    )

else:

    # ==========================================
    # 7. KPI CALCULATIONS
    # ==========================================

    total_sales = filtered_df["Sales"].sum()
    total_profit = filtered_df["Profit"].sum()
    total_orders = filtered_df["Order ID"].nunique()
    total_customers = filtered_df["Customer ID"].nunique()

    profit_margin = (
        total_profit / total_sales * 100
        if total_sales != 0 else 0
    )

    st.subheader("Business Performance Overview")

    kpi1, kpi2, kpi3, kpi4, kpi5 = st.columns(5)

    kpi1.metric(
        "Total Sales",
        f"${total_sales:,.0f}",
        delta=f"${total_sales - sales_target:,.0f} vs target"
    )

    kpi2.metric(
        "Total Profit",
        f"${total_profit:,.0f}",
        delta=f"${total_profit - profit_target:,.0f} vs target"
    )

    kpi3.metric(
        "Total Orders",
        f"{total_orders:,}",
        delta=f"{total_orders - orders_target:,} vs target"
    )

    kpi4.metric(
        "Profit Margin",
        f"{profit_margin:.2f}%",
        delta=f"{profit_margin - margin_target:.2f} percentage points"
    )

    kpi5.metric(
        "Total Customers",
        f"{total_customers:,}"
    )

    st.caption(
        "KPI comparisons use the adjustable targets in the sidebar. "
        "Positive differences indicate performance above target."
    )

    st.divider()


    # ==========================================
    # 8. DATASET OVERVIEW
    # ==========================================

    st.header("Dataset Overview")

    info1, info2, info3 = st.columns(3)

    info1.metric("Filtered Records", f"{len(filtered_df):,}")
    info2.metric("Dataset Columns", f"{df.shape[1]:,}")
    info3.metric(
        "Total Units Sold",
        f"{filtered_df['Quantity'].sum():,}"
    )

    with st.expander("View filtered dataset preview"):
        st.dataframe(
            filtered_df.head(10),
            use_container_width=True
        )

    st.divider()


    # ==========================================
    # 9. AUTOMATED BUSINESS INSIGHTS
    # ==========================================

    st.header("Automated Business Insights")

    insights = []

    best_category = (
        filtered_df.groupby("Category")["Sales"]
        .sum()
        .idxmax()
    )

    best_category_sales = (
        filtered_df.groupby("Category")["Sales"]
        .sum()
        .max()
    )

    best_region = (
        filtered_df.groupby("Region")["Profit"]
        .sum()
        .idxmax()
    )

    best_region_profit = (
        filtered_df.groupby("Region")["Profit"]
        .sum()
        .max()
    )

    best_segment = (
        filtered_df.groupby("Segment")["Sales"]
        .sum()
        .idxmax()
    )

    loss_records = filtered_df[filtered_df["Profit"] < 0]

    loss_value = loss_records["Profit"].sum()

    insights.append(
        f"**Leading category:** {best_category} generates the "
        f"highest sales, totaling ${best_category_sales:,.2f}."
    )

    insights.append(
        f"**Leading region:** {best_region} records the highest "
        f"total profit, at ${best_region_profit:,.2f}."
    )

    insights.append(
        f"**Customer segment:** {best_segment} contributes the "
        "largest share of sales among the selected segments."
    )

    if not loss_records.empty:
        insights.append(
            f"**Loss-making transactions:** {len(loss_records):,} "
            f"records have negative profit, with a combined "
            f"net loss of ${abs(loss_value):,.2f}."
        )
    else:
        insights.append(
            "**Profitability:** No loss-making records appear "
            "in the current selection."
        )

    if profit_margin < margin_target:
        insights.append(
            "**Profitability opportunity:** The current profit "
            f"margin of {profit_margin:.2f}% is below the "
            f"{margin_target:.2f}% target."
        )
    else:
        insights.append(
            "**Profitability performance:** The current profit "
            "margin meets or exceeds the selected target."
        )

    for insight in insights:
        st.markdown(f"- {insight}")

    st.divider()


    # ==========================================
    # 10. MONTHLY SALES AND PROFIT TREND
    # ==========================================

    st.header("Sales and Profit Analysis")

    monthly_data = (
        filtered_df.groupby(
            pd.Grouper(key="Order Date", freq="MS")
        )
        .agg({
            "Sales": "sum",
            "Profit": "sum"
        })
        .reset_index()
    )

    fig_monthly = px.line(
        monthly_data,
        x="Order Date",
        y=["Sales", "Profit"],
        title="Monthly Sales and Profit Trend",
        labels={
            "Order Date": "Month",
            "value": "Amount ($)",
            "variable": "Metric"
        },
        markers=True
    )

    fig_monthly.update_layout(
        hovermode="x unified",
        template="plotly_white"
    )

    st.plotly_chart(
        fig_monthly,
        use_container_width=True
    )


    # ==========================================
    # 11. PRODUCT CATEGORY PERFORMANCE
    # ==========================================

    st.divider()
    st.header("Product Category Performance")

    category_data = (
        filtered_df.groupby("Category")
        .agg({
            "Sales": "sum",
            "Profit": "sum",
            "Quantity": "sum"
        })
        .reset_index()
        .sort_values("Sales", ascending=False)
    )

    fig_category = px.bar(
        category_data,
        x="Category",
        y="Sales",
        color="Category",
        title="Total Sales by Product Category",
        labels={
            "Category": "Product Category",
            "Sales": "Total Sales ($)"
        },
        text_auto=",.0f"
    )

    fig_category.update_layout(
        template="plotly_white",
        showlegend=False
    )

    st.plotly_chart(
        fig_category,
        use_container_width=True
    )

    st.subheader("Category Performance Summary")

    st.dataframe(
        category_data.style.format({
            "Sales": "${:,.2f}",
            "Profit": "${:,.2f}",
            "Quantity": "{:,.0f}"
        }),
        use_container_width=True
    )


    # ==========================================
    # 12. REGIONAL PERFORMANCE
    # ==========================================

    st.divider()
    st.header("Regional Performance Analysis")

    region_data = (
        filtered_df.groupby("Region")
        .agg({
            "Sales": "sum",
            "Profit": "sum",
            "Order ID": "nunique"
        })
        .reset_index()
        .sort_values("Profit", ascending=False)
    )

    fig_region = px.bar(
        region_data,
        x="Region",
        y="Profit",
        color="Region",
        title="Total Profit by Region",
        labels={
            "Region": "Sales Region",
            "Profit": "Total Profit ($)"
        },
        text_auto=",.0f"
    )

    fig_region.update_layout(
        template="plotly_white",
        showlegend=False
    )

    st.plotly_chart(
        fig_region,
        use_container_width=True
    )

    st.subheader("Regional Performance Summary")

    st.dataframe(
        region_data.style.format({
            "Sales": "${:,.2f}",
            "Profit": "${:,.2f}",
            "Order ID": "{:,.0f}"
        }),
        use_container_width=True
    )


    # ==========================================
    # 13. CUSTOMER SEGMENT ANALYSIS
    # ==========================================

    st.divider()
    st.header("Customer Segment Analysis")

    segment_data = (
        filtered_df.groupby("Segment")
        .agg({
            "Sales": "sum",
            "Profit": "sum",
            "Order ID": "nunique",
            "Customer ID": "nunique"
        })
        .reset_index()
        .sort_values("Sales", ascending=False)
    )

    fig_segment = px.bar(
        segment_data,
        x="Segment",
        y=["Sales", "Profit"],
        barmode="group",
        title="Sales and Profit by Customer Segment",
        labels={
            "value": "Amount ($)",
            "Segment": "Customer Segment",
            "variable": "Metric"
        },
        text_auto=",.0f"
    )

    fig_segment.update_layout(
        template="plotly_white"
    )

    st.plotly_chart(
        fig_segment,
        use_container_width=True
    )

    st.subheader("Customer Segment Summary")

    st.dataframe(
        segment_data.style.format({
            "Sales": "${:,.2f}",
            "Profit": "${:,.2f}",
            "Order ID": "{:,.0f}",
            "Customer ID": "{:,.0f}"
        }),
        use_container_width=True
    )


    # ==========================================
    # 14. DISCOUNT IMPACT ANALYSIS
    # ==========================================

    st.divider()
    st.header("Discount Impact Analysis")

    discount_data = (
        filtered_df.groupby("Discount")
        .agg({
            "Sales": "sum",
            "Profit": "sum",
            "Quantity": "sum"
        })
        .reset_index()
        .sort_values("Discount")
    )

    fig_discount = px.scatter(
        filtered_df,
        x="Discount",
        y="Profit",
        color="Category",
        title="Relationship Between Discount and Profit",
        labels={
            "Discount": "Discount Rate",
            "Profit": "Profit ($)"
        },
        opacity=0.55,
        hover_data=["Product Name", "Sales", "Region"]
    )

    fig_discount.update_layout(
        template="plotly_white"
    )

    st.plotly_chart(
        fig_discount,
        use_container_width=True
    )

    st.subheader("Profitability by Discount Level")

    st.dataframe(
        discount_data.style.format({
            "Discount": "{:.0%}",
            "Sales": "${:,.2f}",
            "Profit": "${:,.2f}",
            "Quantity": "{:,.0f}"
        }),
        use_container_width=True
    )


    # ==========================================
    # 15. FILTERED DATA EXPORT
    # ==========================================

    st.divider()
    st.header("Download Filtered Data")

    csv_data = filtered_df.to_csv(index=False).encode("utf-8-sig")

    st.write(
        "Export the records currently displayed by your dashboard filters."
    )

    st.download_button(
        label="📥 Download Filtered Data as CSV",
        data=csv_data,
        file_name="superstore_filtered_data.csv",
        mime="text/csv"
    )


# ==========================================
# 16. FOOTER
# ==========================================

st.divider()

st.caption(
    "Superstore Executive Dashboard | "
    "Developed using Python, Pandas, Streamlit, and Plotly"
)
