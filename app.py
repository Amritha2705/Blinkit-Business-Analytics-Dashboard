
# ============================================
# BLINKIT BUSINESS ANALYTICS DASHBOARD
# ============================================

import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px

# ============================================
# 1. PAGE CONFIGURATION
# ============================================

st.set_page_config(
    page_title="Blinkit Business Analytics",
    page_icon="🛒",
    layout="wide",
    initial_sidebar_state="expanded"
)


# Apply Blinkit-inspired yellow and green dashboard theme
st.markdown("""
<style>

    /* Main dashboard background */
    .stApp {
        background-color: #101820 !important;
        color: #FFFFFF !important;
    }

/* Improve overall dashboard spacing */
.block-container {
    padding-top: 2.5rem;
    padding-bottom: 3rem;
    padding-left: 3rem;
    padding-right: 3rem;
    max-width: 1600px;
}

/* Add space between dashboard sections */
.stPlotlyChart {
    margin-bottom: 25px;
}

/* Improve spacing around section headings */
h2 {
    margin-top: 25px;
    margin-bottom: 18px;
}

    /* Sidebar styling */
    section[data-testid="stSidebar"] {
        background-color: #1C2923 !important;
    }

    /* Main title */
    h1 {
        color: #F8CB46 !important;
        font-weight: 750;
    }
    /* Dashboard title styling */
.main-title {
    color: #F8CB46;
    font-size: 36px;
    font-weight: 750;
    margin-bottom: 5px;
}

/* Dashboard subtitle styling */
.sub-title {
    color: #AAB4C3;
    font-size: 16px;
    margin-bottom: 25px;
}
    /* Section headings */
    h2, h3 {
        color: #84BD00 !important;
        font-weight: 650;
    }

    /* KPI card styling */
    div[data-testid="stMetric"] {
        background-color: #26382F !important;
        border: 1px solid #84BD00 !important;
        padding: 20px;
        border-radius: 12px;
    }

    /* KPI labels */
    div[data-testid="stMetricLabel"] {
        color: #F8CB46 !important;
    }

    /* KPI values */
    div[data-testid="stMetricValue"] {
        color: #FFFFFF !important;
        font-size: 27px;
    }

</style>
""", unsafe_allow_html=True)

# ============================================
# 3. LOAD DATASET
# ============================================

@st.cache_data
def load_data():
    data = pd.read_csv("data/blinkit_cleaned.csv")

    required_columns = [
        "Outlet_Location_Type",
        "Outlet_Type",
        "Outlet_Establishment_Year",
        "Item_Outlet_Sales",
        "Item_MRP",
        "Item_Identifier"
    ]

    missing_columns = [
        col for col in required_columns
        if col not in data.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Missing dataset columns: {missing_columns}"
        )

    data["Item_Outlet_Sales"] = pd.to_numeric(
        data["Item_Outlet_Sales"], errors="coerce"
    )

    data["Item_MRP"] = pd.to_numeric(
        data["Item_MRP"], errors="coerce"
    )

    data["Outlet_Establishment_Year"] = pd.to_numeric(
        data["Outlet_Establishment_Year"], errors="coerce"
    )

    return data


try:
    df = load_data()
    st.success("Dataset loaded successfully!")

except Exception as e:
    st.error(f"Dataset loading error: {e}")
    st.stop()


# ============================================
# 4. DASHBOARD HEADER
# ============================================

st.markdown(
    '<div class="main-title">🛒 Blinkit Business Analytics Dashboard</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="sub-title">'
    'Business insights and sales performance analysis'
    '</div>',
    unsafe_allow_html=True
)


# ============================================
# 5. SIDEBAR FILTERS
# ============================================

st.sidebar.title("🔍 Dashboard Filters")
st.sidebar.markdown("---")

# Outlet Location Filter

location_options = ["All"] + sorted(
    df["Outlet_Location_Type"].dropna().unique().tolist()
)

selected_location = st.sidebar.selectbox(
    "Select Outlet Location",
    location_options
)

# Outlet Type Filter

outlet_options = ["All"] + sorted(
    df["Outlet_Type"].dropna().unique().tolist()
)

selected_outlet = st.sidebar.selectbox(
    "Select Outlet Type",
    outlet_options
)

# Establishment Year Filter

year_options = ["All"] + sorted(
    df["Outlet_Establishment_Year"].dropna().unique().tolist()
)

selected_year = st.sidebar.selectbox(
    "Select Establishment Year",
    year_options
)
# Reset all dashboard filters
if st.sidebar.button("🔄 Reset Filters", use_container_width=True):
    st.rerun()
st.sidebar.markdown("---")

st.sidebar.caption(
    "Use the filters above to explore outlet sales performance."
)


# ============================================
# 6. FILTER DATASET
# ============================================

filtered_df = df.copy()

if selected_location != "All":
    filtered_df = filtered_df[
        filtered_df["Outlet_Location_Type"] == selected_location
    ]

if selected_outlet != "All":
    filtered_df = filtered_df[
        filtered_df["Outlet_Type"] == selected_outlet
    ]

if selected_year != "All":
    filtered_df = filtered_df[
        filtered_df["Outlet_Establishment_Year"] == selected_year
    ]


# ============================================
# 7. FILTERED DATA INFORMATION
# ============================================

st.write(
    f"**Filtered Dataset Records:** "
    f"`{len(filtered_df):,}`"
)

if filtered_df.empty:
    st.warning("No records found for the selected filters.")
    st.stop()


# ============================================
# 8. CALCULATE KPI VALUES
# ============================================

total_sales = filtered_df["Item_Outlet_Sales"].sum()

average_sales = filtered_df["Item_Outlet_Sales"].mean()

total_items = filtered_df["Item_Identifier"].nunique()

if "Outlet_Identifier" in filtered_df.columns:
    total_outlets = filtered_df["Outlet_Identifier"].nunique()
else:
    total_outlets = None


# ============================================
# 9. KPI DASHBOARD
# ============================================

st.subheader("📌 Business Performance Overview")

kpi1, kpi2, kpi3, kpi4 = st.columns(4)

with kpi1:
    st.metric(
        label="💰 Total Sales",
        value=f"₹{total_sales:,.0f}"
    )

with kpi2:
    st.metric(
        label="📊 Average Sales",
        value=f"₹{average_sales:,.2f}"
    )

with kpi3:
    st.metric(
        label="🏪 Total Outlets",
        value=(
            f"{total_outlets:,}"
            if total_outlets is not None else "N/A"
        )
    )

with kpi4:
    st.metric(
        label="📦 Total Products",
        value=f"{total_items:,}"
    )


st.markdown("---")


# ============================================
# 10. CHART CONFIGURATION
# ============================================

# Set a common dark theme for all charts
chart_template = "plotly_dark"

# Common styling for all dashboard charts
common_layout = dict(
    template=chart_template,
    height=300,
margin=dict(l=35, r=35, t=75, b=45),
    # Transparent chart backgrounds
    paper_bgcolor="rgba(0,0,0,0)",
    plot_bgcolor="rgba(0,0,0,0)",

    # Yellow chart titles
    title=dict(
        font=dict(color="#F8CB46", size=18)
    ),

    # White chart text
    font=dict(color="#FFFFFF", size=12),

    legend_title_text=""
)

# ============================================
# 11. CHART 1 - AVERAGE SALES BY OUTLET TYPE
# ============================================

st.subheader("📊 Sales Performance Analysis")

col1, col2 = st.columns(2)

with col1:

    outlet_sales = (
        filtered_df.groupby("Outlet_Type", as_index=False)
        ["Item_Outlet_Sales"].mean()
    )

    fig1 = px.bar(
        outlet_sales,
        x="Outlet_Type",
        y="Item_Outlet_Sales",
        color="Outlet_Type",
        title="Average Sales by Outlet Type",
        labels={
            "Outlet_Type": "Outlet Type",
            "Item_Outlet_Sales": "Average Sales (₹)"
        }
    )

    fig1.update_layout(**common_layout)
    fig1.update_traces(
    marker_color="#84BD00",
    marker_line_width=0,
    hovertemplate="Outlet Type: %{x}<br>Average Sales: ₹%{y:,.2f}<extra></extra>"
)

    st.plotly_chart(
        fig1,
        use_container_width=True,
        key="average_sales_chart"
    )


# ============================================
# 12. CHART 2 - SALES BY OUTLET LOCATION
# ============================================

with col2:

    location_sales = (
        filtered_df.groupby("Outlet_Location_Type", as_index=False)
        ["Item_Outlet_Sales"].sum()
    )

    fig2 = px.pie(
        location_sales,
        names="Outlet_Location_Type",
        values="Item_Outlet_Sales",
        title="Total Sales by Outlet Location",
        hole=0.48
    )

    fig2.update_layout(**common_layout)

        # Apply Blinkit colours and improve pie chart appearance
    fig2.update_traces(
        marker=dict(
            colors=["#84BD00", "#F8CB46", "#2ECC71"],
            line=dict(color="#101820", width=3)
        ),
        textposition="inside",
        textinfo="percent+label",
        hovertemplate="%{label}<br>Sales: ₹%{value:,.2f}<extra></extra>"
    )

    st.plotly_chart(
        fig2,
        use_container_width=True,
        key="location_sales_chart"
    )


# ============================================
# 13. CHART 3 - SALES BY ESTABLISHMENT YEAR
# ============================================

col3, col4 = st.columns(2)

with col3:

    year_sales = (
        filtered_df.groupby(
            "Outlet_Establishment_Year",
            as_index=False
        )["Item_Outlet_Sales"].sum()
        .sort_values("Outlet_Establishment_Year")
    )

    fig3 = px.line(
        year_sales,
        x="Outlet_Establishment_Year",
        y="Item_Outlet_Sales",
        markers=True,
        title="Total Sales by Establishment Year",
        labels={
            "Outlet_Establishment_Year": "Establishment Year",
            "Item_Outlet_Sales": "Total Sales (₹)"
        }
    )

    # Style the line chart with Blinkit green and yellow markers
    fig3.update_traces(
        line=dict(color="#84BD00", width=3),
        marker=dict(
            size=9,
            color="#F8CB46",
            line=dict(color="#84BD00", width=2)
        ),
        hovertemplate="Year: %{x}<br>Sales: ₹%{y:,.2f}<extra></extra>"
    )

    fig3.update_layout(**common_layout)

    st.plotly_chart(
        fig3,
        use_container_width=True,
        key="year_sales_chart"
    )


# ============================================
# 14. CHART 4 - TOP 10 PRODUCTS
# ============================================

with col4:

    top_products = (
        filtered_df.groupby(
            "Item_Identifier",
            as_index=False
        )["Item_Outlet_Sales"].sum()
        .nlargest(10, "Item_Outlet_Sales")
        .sort_values("Item_Outlet_Sales", ascending=True)
    )

    fig4 = px.bar(
        top_products,
        x="Item_Outlet_Sales",
        y="Item_Identifier",
        orientation="h",
        title="Top 10 Products by Sales",
        labels={
            "Item_Identifier": "Product ID",
            "Item_Outlet_Sales": "Total Sales (₹)"
        }
    )

    fig4.update_layout(**common_layout)
    fig4.update_traces(
    marker_color="#84BD00",
    marker_line_width=0
)

    fig4.update_traces(
        hovertemplate="%{y}<br>Sales: ₹%{x:,.2f}<extra></extra>"
    )

    st.plotly_chart(
        fig4,
        use_container_width=True,
        key="top_products_chart"
    )


# ============================================
# 15. DATA SUMMARY
# ============================================

st.markdown("---")

st.subheader("📋 Filtered Dataset Preview")

st.dataframe(
    filtered_df.head(10),
    use_container_width=True,
    hide_index=True
)


# ============================================
# 16. FOOTER
# ============================================

st.markdown("---")

st.caption(
    "Blinkit Business Analytics Dashboard | "
    "Interactive Sales Performance Analysis"
)
