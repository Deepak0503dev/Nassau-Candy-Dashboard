
# ============================================================
# NASSAU CANDY - PROFESSIONAL SHIPPING ANALYTICS DASHBOARD
# ============================================================
# Developed using:
# Python | Pandas | Streamlit | Plotly
#
# Main Features:
# 1. Professional Dark Theme
# 2. Interactive Sidebar Filters
# 3. Business KPI Cards
# 4. Sales Performance Analysis
# 5. Shipping Performance Analysis
# 6. Delay Status Analysis
# 7. Product Performance Analysis
# 8. Regional Performance Analysis
# 9. Factory Location Map
# 10. Data Quality Analysis
# 11. Interactive Data Explorer
# 12. CSV Export
# ============================================================


# ============================================================
# 1. IMPORT LIBRARIES
# ============================================================

import streamlit as st
import pandas as pd
import numpy as np
from pathlib import Path

import plotly.express as px
import plotly.graph_objects as go

from datetime import date


# ============================================================
# 2. PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="Nassau Candy | Shipping Analytics",
    page_icon="📦",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ============================================================
# 3. GLOBAL CONFIGURATION
# ============================================================

# CSV file is located in the same folder as dashboard.py
DATA_PATH = Path(__file__).resolve().parent / "nassau_candy_final.csv"

APP_TITLE = "NASSAU CANDY"

APP_SUBTITLE = "Shipping & Business Intelligence Dashboard"

CHART_TEMPLATE = "plotly_dark"

PRIMARY_COLOR = "#38BDF8"

SECONDARY_COLOR = "#34D399"

WARNING_COLOR = "#FBBF24"

DANGER_COLOR = "#FB7185"

PURPLE_COLOR = "#A78BFA"

BACKGROUND_COLOR = "#0B1220"

CARD_COLOR = "#172235"

BORDER_COLOR = "#334155"

TEXT_COLOR = "#F8FAFC"

MUTED_COLOR = "#CBD5E1"

CHART_COLORS = [
    "#38BDF8",
    "#34D399",
    "#FBBF24",
    "#A78BFA",
    "#FB7185",
    "#22D3EE",
    "#818CF8",
    "#F97316"
]


# ============================================================
# 4. PROFESSIONAL DARK THEME CSS
# ============================================================

st.markdown("""
<style>

/* ----------------------------------------------------------
   MAIN APPLICATION
---------------------------------------------------------- */

.stApp {
    background-color: #0B1220;
    color: #F8FAFC;
}

/* ----------------------------------------------------------
   MAIN CONTENT AREA
---------------------------------------------------------- */

.main .block-container {
    padding-top: 1.5rem;
    padding-bottom: 2rem;
    max-width: 1500px;
}

/* ----------------------------------------------------------
   SIDEBAR
---------------------------------------------------------- */

[data-testid="stSidebar"] {
    background-color: #111827;
    border-right: 1px solid #334155;
}

[data-testid="stSidebar"] * {
    color: #F8FAFC !important;
}

[data-testid="stSidebar"] h1,
[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3 {
    color: #FFFFFF !important;
}

/* ----------------------------------------------------------
   HEADINGS
---------------------------------------------------------- */

h1 {
    color: #FFFFFF !important;
    font-weight: 800 !important;
    letter-spacing: -0.5px;
}

h2, h3, h4 {
    color: #F8FAFC !important;
    font-weight: 700 !important;
}

/* ----------------------------------------------------------
   GENERAL TEXT
---------------------------------------------------------- */

p {
    color: #CBD5E1;
}

label {
    color: #E2E8F0 !important;
}

.stMarkdown {
    color: #E2E8F0;
}

/* ----------------------------------------------------------
   KPI CARDS
---------------------------------------------------------- */

[data-testid="stMetric"] {
    background-color: #172235;
    border: 1px solid #334155;
    padding: 18px;
    border-radius: 12px;
    box-shadow: 0px 4px 12px rgba(0,0,0,0.20);
}

[data-testid="stMetricLabel"] {
    color: #CBD5E1 !important;
    font-size: 14px !important;
}

[data-testid="stMetricValue"] {
    color: #FFFFFF !important;
    font-size: 27px !important;
    font-weight: 800 !important;
}

[data-testid="stMetricDelta"] {
    color: #34D399 !important;
}

/* ----------------------------------------------------------
   INPUTS AND DROPDOWNS
---------------------------------------------------------- */

div[data-baseweb="select"] {
    background-color: #172235;
}

div[data-baseweb="select"] * {
    color: #FFFFFF !important;
}

div[data-baseweb="input"] input {
    color: #FFFFFF !important;
    background-color: #172235 !important;
}

div[data-baseweb="popover"] {
    background-color: #172235;
}

div[data-baseweb="popover"] * {
    color: #FFFFFF !important;
}

/* ----------------------------------------------------------
   BUTTONS
---------------------------------------------------------- */

.stButton button {
    background-color: #2563EB;
    color: #FFFFFF !important;
    border: none;
    border-radius: 8px;
    padding: 8px 18px;
    font-weight: 600;
}

.stButton button:hover {
    background-color: #1D4ED8;
    color: #FFFFFF !important;
}

/* ----------------------------------------------------------
   DOWNLOAD BUTTON
---------------------------------------------------------- */

.stDownloadButton button {
    background-color: #2563EB;
    color: #FFFFFF !important;
    border: none;
    border-radius: 8px;
    font-weight: 600;
}

/* ----------------------------------------------------------
   DATAFRAME
---------------------------------------------------------- */

[data-testid="stDataFrame"] {
    border: 1px solid #334155;
    border-radius: 10px;
}

/* ----------------------------------------------------------
   TABS
---------------------------------------------------------- */

button[data-baseweb="tab"] {
    color: #CBD5E1 !important;
    font-weight: 600;
}

button[data-baseweb="tab"][aria-selected="true"] {
    color: #38BDF8 !important;
}

/* ----------------------------------------------------------
   DIVIDER
---------------------------------------------------------- */

hr {
    border-color: #334155;
}

/* ----------------------------------------------------------
   CUSTOM DASHBOARD HEADER
---------------------------------------------------------- */

.dashboard-subtitle {
    color: #94A3B8;
    font-size: 15px;
    margin-top: -10px;
}

.section-description {
    color: #94A3B8;
    font-size: 13px;
}

/* ----------------------------------------------------------
   INFO AND ALERTS
---------------------------------------------------------- */

[data-testid="stAlert"] {
    border-radius: 10px;
}

/* ----------------------------------------------------------
   FOOTER
---------------------------------------------------------- */

.dashboard-footer {
    text-align: center;
    color: #94A3B8;
    padding: 20px;
    font-size: 13px;
}

/* ----------------------------------------------------------
   RESPONSIVE LAYOUT
---------------------------------------------------------- */

@media (max-width: 768px) {

    .main .block-container {
        padding-left: 1rem;
        padding-right: 1rem;
    }

    [data-testid="stMetricValue"] {
        font-size: 20px !important;
    }

}

</style>
""", unsafe_allow_html=True)


# ============================================================
# 5. HELPER FUNCTIONS
# ============================================================

def has_columns(data, columns):

    """
    Check whether required columns exist in dataframe.
    """

    return all(
        column in data.columns
        for column in columns
    )


def format_currency(value):

    """
    Format numeric values as currency.
    """

    if pd.isna(value):
        return "$0"

    return f"${value:,.0f}"


def format_number(value):

    """
    Format numbers with commas.
    """

    if pd.isna(value):
        return "0"

    return f"{value:,.0f}"


def safe_sum(data, column):

    """
    Safely calculate column sum.
    """

    if column not in data.columns:
        return 0

    return data[column].sum()


def safe_mean(data, column):

    """
    Safely calculate column average.
    """

    if column not in data.columns:
        return np.nan

    return data[column].mean()


def show_chart(fig, height=400):

    """
    Apply consistent professional styling to Plotly charts.
    """

    fig.update_layout(

        template=CHART_TEMPLATE,

        height=height,

        font=dict(
            family="Arial",
            size=12,
            color=TEXT_COLOR
        ),

        paper_bgcolor=BACKGROUND_COLOR,

        plot_bgcolor=CARD_COLOR,

        margin=dict(
            l=25,
            r=25,
            t=65,
            b=35
        ),

        title_font=dict(
            size=19,
            color=TEXT_COLOR
        ),

        legend=dict(
            font=dict(
                color=TEXT_COLOR,
                size=11
            ),
            bgcolor="rgba(0,0,0,0)"
        ),

        xaxis=dict(
            title_font=dict(color=TEXT_COLOR),
            tickfont=dict(color=MUTED_COLOR),
            gridcolor=BORDER_COLOR,
            zerolinecolor=BORDER_COLOR
        ),

        yaxis=dict(
            title_font=dict(color=TEXT_COLOR),
            tickfont=dict(color=MUTED_COLOR),
            gridcolor=BORDER_COLOR,
            zerolinecolor=BORDER_COLOR
        )

    )

    return fig


def show_empty_message(message):

    """
    Display message when data is unavailable.
    """

    st.info(message)


def section_heading(title, description=None):

    """
    Display consistent section heading.
    """

    st.subheader(title)

    if description:

        st.markdown(
            f'<p class="section-description">{description}</p>',
            unsafe_allow_html=True
        )


# ============================================================
# 6. DATA LOADING AND PREPROCESSING
# ============================================================

@st.cache_data(show_spinner="Loading Nassau Candy dataset...")

def load_data():

    """
    Load and preprocess the dataset.

    IMPORTANT:
    The dataframe is consistently named data throughout
    this function. This fixes the previous NameError.
    """

    # --------------------------------------------------------
    # LOAD CSV
    # --------------------------------------------------------

    data = pd.read_csv(DATA_PATH)

    # --------------------------------------------------------
    # CLEAN COLUMN NAMES
    # --------------------------------------------------------

    data.columns = (
        data.columns
        .astype(str)
        .str.strip()
    )

    # --------------------------------------------------------
    # REMOVE COMPLETELY EMPTY ROWS
    # --------------------------------------------------------

    data = data.dropna(how="all").copy()

    # --------------------------------------------------------
    # CONVERT DATE COLUMNS
    # --------------------------------------------------------

    date_columns = [
        "Order Date",
        "Ship Date"
    ]

    for column in date_columns:

        if column in data.columns:

            data[column] = pd.to_datetime(
                data[column],
                errors="coerce"
            )

    # --------------------------------------------------------
    # CONVERT NUMERIC COLUMNS
    # --------------------------------------------------------

    numeric_columns = [
        "Sales",
        "Units",
        "Gross Profit",
        "Cost",
        "Lead Time",
        "Factory Latitude",
        "Factory Longitude"
    ]

    for column in numeric_columns:

        if column in data.columns:

            data[column] = pd.to_numeric(
                data[column],
                errors="coerce"
            )

    # --------------------------------------------------------
    # CALCULATE LEAD TIME IF NOT AVAILABLE
    # --------------------------------------------------------

    if (
        "Lead Time" not in data.columns
        and has_columns(
            data,
            ["Order Date", "Ship Date"]
        )
    ):

        data["Lead Time"] = (

            data["Ship Date"] -
            data["Order Date"]

        ).dt.days

    # --------------------------------------------------------
    # CREATE DELAY STATUS IF NOT AVAILABLE
    # --------------------------------------------------------

    if (
        "Delay Status" not in data.columns
        and "Lead Time" in data.columns
    ):

        valid_lead = data["Lead Time"].dropna()

        data["Delay Status"] = "Unknown"

        if not valid_lead.empty:

            threshold = valid_lead.quantile(0.75)

            valid_mask = data["Lead Time"].notna()

            data.loc[
                valid_mask,
                "Delay Status"
            ] = (

                data.loc[
                    valid_mask,
                    "Lead Time"
                ]

                .gt(threshold)

                .map({
                    True: "Delayed",
                    False: "Not Delayed"
                })

            )

    # --------------------------------------------------------
    # CLEAN TEXT COLUMNS
    # --------------------------------------------------------

    text_columns = [

        "Region",
        "Ship Mode",
        "Division",
        "Product Name",
        "Customer ID",
        "Country/Region",
        "State/Province",
        "City",
        "Factory"

    ]

    for column in text_columns:

        if column in data.columns:

            data[column] = (
                data[column]
                .astype("string")
                .str.strip()
            )

    # --------------------------------------------------------
    # RETURN PROCESSED DATA
    # --------------------------------------------------------

    return data


# ============================================================
# 7. LOAD DATA WITH ERROR HANDLING
# ============================================================

try:

    df = load_data()

except FileNotFoundError:

    st.error(
        "Dataset file was not found. "
        "Please verify the CSV file path."
    )

    st.code(DATA_PATH)

    st.stop()

except pd.errors.EmptyDataError:

    st.error(
        "The CSV file is empty."
    )

    st.stop()

except Exception as error:

    st.error(
        f"Dataset loading failed: {error}"
    )

    st.exception(error)

    st.stop()


# ============================================================
# 8. DATASET VALIDATION
# ============================================================

if df.empty:

    st.error(
        "The dataset contains no records."
    )

    st.stop()


if "Sales" not in df.columns:

    st.warning(
        "Sales column is not available. "
        "Sales KPIs and charts will be limited."
    )


# ============================================================
# 9. DASHBOARD HEADER
# ============================================================

header_col1, header_col2 = st.columns(
    [3, 1]
)

with header_col1:

    st.title("📦 Nassau Candy")

    st.markdown(
        '<p class="dashboard-subtitle">'
        'Shipping & Business Intelligence Dashboard'
        '</p>',
        unsafe_allow_html=True
    )

with header_col2:

    st.markdown(
        f"""
        <div style="
            text-align:right;
            padding-top:20px;
            color:#94A3B8;
            font-size:13px;
        ">
            <b style="color:#38BDF8;">LIVE ANALYTICS</b>
            <br>
            Dataset: {len(df):,} Records
        </div>
        """,
        unsafe_allow_html=True
    )


st.divider()


# ============================================================
# 10. SIDEBAR FILTERS
# ============================================================

st.sidebar.title("🎛️ Dashboard Controls")

st.sidebar.markdown(
    "Use filters to explore business performance."
)

st.sidebar.divider()


# Start with complete dataframe

filtered_df = df.copy()


# ------------------------------------------------------------
# REGION FILTER
# ------------------------------------------------------------

if "Region" in df.columns:

    region_options = sorted(
        df["Region"]
        .dropna()
        .astype(str)
        .unique()
        .tolist()
    )

    selected_regions = st.sidebar.multiselect(
        "🌍 Select Region",
        options=region_options,
        default=region_options,
        key="region_filter"
    )

    if selected_regions:

        filtered_df = filtered_df[
            filtered_df["Region"]
            .astype(str)
            .isin(selected_regions)
        ]


# ------------------------------------------------------------
# SHIPPING MODE FILTER
# ------------------------------------------------------------

if "Ship Mode" in df.columns:

    ship_mode_options = sorted(
        df["Ship Mode"]
        .dropna()
        .astype(str)
        .unique()
        .tolist()
    )

    selected_ship_modes = st.sidebar.multiselect(
        "🚚 Shipping Mode",
        options=ship_mode_options,
        default=ship_mode_options,
        key="ship_mode_filter"
    )

    if selected_ship_modes:

        filtered_df = filtered_df[
            filtered_df["Ship Mode"]
            .astype(str)
            .isin(selected_ship_modes)
        ]


# ------------------------------------------------------------
# DIVISION FILTER
# ------------------------------------------------------------

if "Division" in df.columns:

    division_options = sorted(
        df["Division"]
        .dropna()
        .astype(str)
        .unique()
        .tolist()
    )

    selected_divisions = st.sidebar.multiselect(
        "📦 Select Division",
        options=division_options,
        default=division_options,
        key="division_filter"
    )

    if selected_divisions:

        filtered_df = filtered_df[
            filtered_df["Division"]
            .astype(str)
            .isin(selected_divisions)
        ]


# ------------------------------------------------------------
# DATE FILTER
# ------------------------------------------------------------

if "Order Date" in df.columns:

    valid_dates = filtered_df["Order Date"].dropna()

    if not valid_dates.empty:

        min_date = valid_dates.min().date()

        max_date = valid_dates.max().date()

        date_range = st.sidebar.date_input(

            "📅 Order Date Range",

            value=(
                min_date,
                max_date
            ),

            min_value=min_date,

            max_value=max_date,

            key="order_date_filter"

        )

        if (
            isinstance(date_range, (tuple, list))
            and len(date_range) == 2
        ):

            start_date, end_date = date_range

            filtered_df = filtered_df[
                filtered_df["Order Date"].dt.date.between(
                    start_date,
                    end_date
                )
            ]


# ------------------------------------------------------------
# FILTER SUMMARY
# ------------------------------------------------------------

st.sidebar.divider()

st.sidebar.markdown("### 📊 Filter Summary")

st.sidebar.metric(
    "Original Records",
    f"{len(df):,}"
)

st.sidebar.metric(
    "Filtered Records",
    f"{len(filtered_df):,}"
)

st.sidebar.metric(
    "Records Removed",
    f"{len(df) - len(filtered_df):,}"
)


# ============================================================
# 11. GLOBAL BUSINESS METRICS
# ============================================================

total_records = len(filtered_df)

total_sales = safe_sum(
    filtered_df,
    "Sales"
)

total_profit = safe_sum(
    filtered_df,
    "Gross Profit"
)

total_units = safe_sum(
    filtered_df,
    "Units"
)

total_cost = safe_sum(
    filtered_df,
    "Cost"
)

average_lead_time = safe_mean(
    filtered_df,
    "Lead Time"
)

unique_customers = (

    filtered_df["Customer ID"].nunique()

    if "Customer ID" in filtered_df.columns

    else 0

)

unique_products = (

    filtered_df["Product Name"].nunique()

    if "Product Name" in filtered_df.columns

    else 0

)

profit_margin = (

    (total_profit / total_sales) * 100

    if total_sales != 0

    else 0

)


# ============================================================
# 12. KPI CARDS
# ============================================================

section_heading(
    "📊 Business Overview",
    "Key performance indicators based on the selected filters."
)


kpi1, kpi2, kpi3, kpi4 = st.columns(4)


with kpi1:

    st.metric(
        "Total Sales",
        format_currency(total_sales)
    )


with kpi2:

    st.metric(
        "Gross Profit",
        format_currency(total_profit)
    )


with kpi3:

    st.metric(
        "Total Units Sold",
        format_number(total_units)
    )


with kpi4:

    st.metric(
        "Total Records",
        format_number(total_records)
    )


kpi5, kpi6, kpi7, kpi8 = st.columns(4)


with kpi5:

    st.metric(
        "Unique Customers",
        format_number(unique_customers)
    )


with kpi6:

    st.metric(
        "Unique Products",
        format_number(unique_products)
    )


with kpi7:

    st.metric(
        "Profit Margin",
        f"{profit_margin:.2f}%"
    )


with kpi8:

    st.metric(
        "Average Lead Time",
        (
            f"{average_lead_time:.1f} Days"
            if pd.notna(average_lead_time)
            else "N/A"
        )
    )


st.divider()


# ============================================================
# 13. DASHBOARD NAVIGATION TABS
# ============================================================

tab1, tab2, tab3, tab4, tab5, tab6 = st.tabs([

    "📈 Sales Overview",

    "🚚 Shipping Analytics",

    "📦 Product Insights",

    "🌍 Regional Analysis",

    "🏭 Factory Analysis",

    "📋 Data Explorer"

])


# ============================================================
# 14. SALES OVERVIEW
# ============================================================

with tab1:

    section_heading(
        "📈 Sales Performance Analysis",
        "Understand sales trends, profitability and business contribution."
    )


    # --------------------------------------------------------
    # SALES CHARTS
    # --------------------------------------------------------

    sales_col1, sales_col2 = st.columns(2)


    # --------------------------------------------------------
    # MONTHLY SALES TREND
    # --------------------------------------------------------

    with sales_col1:

        st.markdown("#### Monthly Sales Trend")

        if has_columns(
            filtered_df,
            ["Order Date", "Sales"]
        ):

            monthly_data = filtered_df.dropna(
                subset=["Order Date"]
            ).copy()

            monthly_data["Month"] = (
                monthly_data["Order Date"]
                .dt.to_period("M")
                .astype(str)
            )

            monthly_sales = (

                monthly_data

                .groupby("Month", as_index=False)

                ["Sales"]

                .sum()

                .sort_values("Month")

            )

            if not monthly_sales.empty:

                fig = px.line(

                    monthly_sales,

                    x="Month",

                    y="Sales",

                    markers=True,

                    color_discrete_sequence=[
                        PRIMARY_COLOR
                    ]

                )

                fig.update_traces(
                    line_width=3,
                    marker_size=8
                )

                fig.update_yaxes(
                    title="Total Sales"
                )

                st.plotly_chart(
                    show_chart(fig, 420),
                    use_container_width=True
                )

            else:

                show_empty_message(
                    "No valid monthly sales data available."
                )

        else:

            show_empty_message(
                "Order Date or Sales column is missing."
            )


    # --------------------------------------------------------
    # SALES BY REGION
    # --------------------------------------------------------

    with sales_col2:

        st.markdown("#### Sales by Region")

        if has_columns(
            filtered_df,
            ["Region", "Sales"]
        ):

            region_sales = (

                filtered_df

                .groupby("Region", as_index=False)

                ["Sales"]

                .sum()

                .sort_values(
                    "Sales",
                    ascending=False
                )

            )

            fig = px.bar(

                region_sales,

                x="Region",

                y="Sales",

                color="Sales",

                color_continuous_scale="Blues",

                text_auto=".2s"

            )

            fig.update_traces(
                textposition="outside"
            )

            st.plotly_chart(
                show_chart(fig, 420),
                use_container_width=True
            )

        else:

            show_empty_message(
                "Region or Sales column is missing."
            )


    st.divider()


    # --------------------------------------------------------
    # DIVISION SALES CONTRIBUTION
    # --------------------------------------------------------

    sales_col3, sales_col4 = st.columns(2)


    with sales_col3:

        st.markdown("#### Sales by Division")

        if has_columns(
            filtered_df,
            ["Division", "Sales"]
        ):

            division_sales = (

                filtered_df

                .groupby("Division", as_index=False)

                ["Sales"]

                .sum()

                .sort_values(
                    "Sales",
                    ascending=False
                )

            )

            fig = px.pie(

                division_sales,

                names="Division",

                values="Sales",

                hole=0.58,

                color_discrete_sequence=CHART_COLORS

            )

            fig.update_traces(
                textposition="inside",
                textinfo="percent+label"
            )

            st.plotly_chart(
                show_chart(fig, 420),
                use_container_width=True
            )

        else:

            show_empty_message(
                "Division or Sales column is missing."
            )


    # --------------------------------------------------------
    # PROFITABILITY ANALYSIS
    # --------------------------------------------------------

    with sales_col4:

        st.markdown("#### Gross Profit by Region")

        if has_columns(
            filtered_df,
            ["Region", "Gross Profit"]
        ):

            profit_region = (

                filtered_df

                .groupby("Region", as_index=False)

                ["Gross Profit"]

                .sum()

                .sort_values(
                    "Gross Profit",
                    ascending=False
                )

            )

            fig = px.bar(

                profit_region,

                x="Region",

                y="Gross Profit",

                color="Gross Profit",

                color_continuous_scale="Greens"

            )

            st.plotly_chart(
                show_chart(fig, 420),
                use_container_width=True
            )

        else:

            show_empty_message(
                "Region or Gross Profit column is missing."
            )


    # --------------------------------------------------------
    # SALES SUMMARY TABLE
    # --------------------------------------------------------

    st.divider()

    st.markdown("#### 📋 Regional Sales Summary")

    if has_columns(
        filtered_df,
        ["Region", "Sales", "Gross Profit"]
    ):

        sales_summary = (

            filtered_df

            .groupby("Region", as_index=False)

            .agg({

                "Sales": "sum",

                "Gross Profit": "sum"

            })

        )

        sales_summary["Profit Margin %"] = np.where(

            sales_summary["Sales"] != 0,

            (
                sales_summary["Gross Profit"] /
                sales_summary["Sales"]
            ) * 100,

            0

        )

        st.dataframe(

            sales_summary.style.format({

                "Sales": "${:,.2f}",

                "Gross Profit": "${:,.2f}",

                "Profit Margin %": "{:.2f}%"

            }),

            use_container_width=True,

            hide_index=True

        )


# ============================================================
# 15. SHIPPING ANALYTICS
# ============================================================

with tab2:

    section_heading(
        "🚚 Shipping Performance Analysis",
        "Analyze shipping methods, lead time and delay classification."
    )


    # --------------------------------------------------------
    # SHIPPING KPIs
    # --------------------------------------------------------

    shipping_total = len(filtered_df)

    delayed_records = 0

    not_delayed_records = 0

    unknown_records = 0


    if "Delay Status" in filtered_df.columns:

        delay_counts = (
            filtered_df["Delay Status"]
            .value_counts()
        )

        delayed_records = int(
            delay_counts.get("Delayed", 0)
        )

        not_delayed_records = int(
            delay_counts.get("Not Delayed", 0)
        )

        unknown_records = int(
            delay_counts.get("Unknown", 0)
        )


    delay_rate = (

        delayed_records / shipping_total * 100

        if shipping_total > 0

        else 0

    )


    ship_kpi1, ship_kpi2, ship_kpi3 = st.columns(3)


    ship_kpi1.metric(
        "Delayed Records",
        f"{delayed_records:,}"
    )


    ship_kpi2.metric(
        "Not Delayed Records",
        f"{not_delayed_records:,}"
    )


    ship_kpi3.metric(
        "Relative Delay Share",
        f"{delay_rate:.2f}%"
    )


    st.divider()


    # --------------------------------------------------------
    # SHIPPING MODE ANALYSIS
    # --------------------------------------------------------

    ship_col1, ship_col2 = st.columns(2)


    with ship_col1:

        st.markdown("#### Orders by Shipping Mode")

        if "Ship Mode" in filtered_df.columns:

            ship_mode_data = (

                filtered_df["Ship Mode"]

                .value_counts()

                .reset_index()

            )

            ship_mode_data.columns = [
                "Ship Mode",
                "Orders"
            ]

            fig = px.bar(

                ship_mode_data,

                x="Ship Mode",

                y="Orders",

                color="Ship Mode",

                text_auto=True,

                color_discrete_sequence=CHART_COLORS

            )

            st.plotly_chart(
                show_chart(fig, 400),
                use_container_width=True
            )

        else:

            show_empty_message(
                "Ship Mode column is missing."
            )


    # --------------------------------------------------------
    # LEAD TIME DISTRIBUTION
    # --------------------------------------------------------

    with ship_col2:

        st.markdown("#### Lead Time Distribution")

        if "Lead Time" in filtered_df.columns:

            lead_data = filtered_df.dropna(
                subset=["Lead Time"]
            )

            if not lead_data.empty:

                fig = px.histogram(

                    lead_data,

                    x="Lead Time",

                    nbins=30,

                    color_discrete_sequence=[
                        PRIMARY_COLOR
                    ]

                )

                st.plotly_chart(
                    show_chart(fig, 400),
                    use_container_width=True
                )

            else:

                show_empty_message(
                    "No valid Lead Time values available."
                )

        else:

            show_empty_message(
                "Lead Time column is missing."
            )


    st.divider()


    # --------------------------------------------------------
    # DELAY STATUS DISTRIBUTION
    # --------------------------------------------------------

    delay_col1, delay_col2 = st.columns(2)


    with delay_col1:

        st.markdown("#### Delay Status Distribution")

        if "Delay Status" in filtered_df.columns:

            delay_data = (

                filtered_df["Delay Status"]

                .value_counts()

                .reset_index()

            )

            delay_data.columns = [
                "Delay Status",
                "Records"
            ]

            fig = px.pie(

                delay_data,

                names="Delay Status",

                values="Records",

                hole=0.55,

                color_discrete_sequence=[
                    DANGER_COLOR,
                    SECONDARY_COLOR,
                    "#94A3B8"
                ]

            )

            st.plotly_chart(
                show_chart(fig, 400),
                use_container_width=True
            )

        else:

            show_empty_message(
                "Delay Status column is missing."
            )


    # --------------------------------------------------------
    # LEAD TIME BY SHIPPING MODE
    # --------------------------------------------------------

    with delay_col2:

        st.markdown("#### Average Lead Time by Ship Mode")

        if has_columns(
            filtered_df,
            ["Ship Mode", "Lead Time"]
        ):

            avg_ship_lead = (

                filtered_df

                .groupby("Ship Mode", as_index=False)

                ["Lead Time"]

                .mean()

                .sort_values("Lead Time")

            )

            fig = px.bar(

                avg_ship_lead,

                x="Ship Mode",

                y="Lead Time",

                color="Lead Time",

                color_continuous_scale="Oranges",

                text_auto=".1f"

            )

            st.plotly_chart(
                show_chart(fig, 400),
                use_container_width=True
            )

        else:

            show_empty_message(
                "Ship Mode or Lead Time column is missing."
            )


    # --------------------------------------------------------
    # SHIPPING NOTE
    # --------------------------------------------------------

    st.divider()

    st.info(
        "Interpretation note: If Delay Status was generated "
        "using the 75th percentile of Lead Time, 'Delayed' "
        "means above that dataset threshold. It does not confirm "
        "a contractual or customer delivery delay."
    )


# ============================================================
# 16. PRODUCT INSIGHTS
# ============================================================

with tab3:

    section_heading(
        "📦 Product Performance Analysis",
        "Identify top-performing products by revenue and quantity."
    )


    product_col1, product_col2 = st.columns(2)


    # --------------------------------------------------------
    # TOP 10 PRODUCTS BY SALES
    # --------------------------------------------------------

    with product_col1:

        st.markdown("#### Top 10 Products by Sales")

        if has_columns(
            filtered_df,
            ["Product Name", "Sales"]
        ):

            top_products = (

                filtered_df

                .groupby("Product Name", as_index=False)

                ["Sales"]

                .sum()

                .sort_values(
                    "Sales",
                    ascending=False
                )

                .head(10)

                .sort_values("Sales")

            )

            fig = px.bar(

                top_products,

                x="Sales",

                y="Product Name",

                orientation="h",

                color="Sales",

                color_continuous_scale="Teal",

                text_auto=".2s"

            )

            st.plotly_chart(
                show_chart(fig, 500),
                use_container_width=True
            )

        else:

            show_empty_message(
                "Product Name or Sales column is missing."
            )


    # --------------------------------------------------------
    # TOP 10 PRODUCTS BY UNITS
    # --------------------------------------------------------

    with product_col2:

        st.markdown("#### Top 10 Products by Units Sold")

        if has_columns(
            filtered_df,
            ["Product Name", "Units"]
        ):

            top_units = (

                filtered_df

                .groupby("Product Name", as_index=False)

                ["Units"]

                .sum()

                .sort_values(
                    "Units",
                    ascending=False
                )

                .head(10)

                .sort_values("Units")

            )

            fig = px.bar(

                top_units,

                x="Units",

                y="Product Name",

                orientation="h",

                color="Units",

                color_continuous_scale="Viridis",

                text_auto=True

            )

            st.plotly_chart(
                show_chart(fig, 500),
                use_container_width=True
            )

        else:

            show_empty_message(
                "Product Name or Units column is missing."
            )


    st.divider()


    # --------------------------------------------------------
    # PRODUCT PROFIT ANALYSIS
    # --------------------------------------------------------

    st.markdown("#### Product Gross Profit Analysis")

    if has_columns(
        filtered_df,
        ["Product Name", "Gross Profit"]
    ):

        product_profit = (

            filtered_df

            .groupby("Product Name", as_index=False)

            ["Gross Profit"]

            .sum()

            .sort_values(
                "Gross Profit",
                ascending=False
            )

            .head(10)

        )

        fig = px.bar(

            product_profit,

            x="Product Name",

            y="Gross Profit",

            color="Gross Profit",

            color_continuous_scale="Greens"

        )

        fig.update_xaxes(
            tickangle=-35
        )

        st.plotly_chart(
            show_chart(fig, 500),
            use_container_width=True
        )

    else:

        show_empty_message(
            "Product Name or Gross Profit column is missing."
        )


    # --------------------------------------------------------
    # PRODUCT SUMMARY TABLE
    # --------------------------------------------------------

    st.divider()

    st.markdown("#### Product Performance Summary")

    if has_columns(
        filtered_df,
        ["Product Name", "Sales", "Units"]
    ):

        product_summary = (

            filtered_df

            .groupby("Product Name", as_index=False)

            .agg({

                "Sales": "sum",

                "Units": "sum"

            })

            .sort_values(
                "Sales",
                ascending=False
            )

        )

        product_summary["Average Sales per Unit"] = np.where(

            product_summary["Units"] != 0,

            product_summary["Sales"] /
            product_summary["Units"],

            0

        )

        st.dataframe(

            product_summary.head(20).style.format({

                "Sales": "${:,.2f}",

                "Units": "{:,.0f}",

                "Average Sales per Unit": "${:,.2f}"

            }),

            use_container_width=True,

            hide_index=True

        )


# ============================================================
# 17. REGIONAL ANALYSIS
# ============================================================

with tab4:

    section_heading(
        "🌍 Regional Business Analysis",
        "Compare sales, profit and order distribution across regions."
    )


    if has_columns(
        filtered_df,
        ["Region", "Sales", "Gross Profit"]
    ):

        regional_summary = (

            filtered_df

            .groupby("Region", as_index=False)

            .agg({

                "Sales": "sum",

                "Gross Profit": "sum"

            })

            .sort_values(
                "Sales",
                ascending=False
            )

        )


        # ----------------------------------------------------
        # SALES VS PROFIT COMPARISON
        # ----------------------------------------------------

        fig = go.Figure()


        fig.add_trace(

            go.Bar(

                x=regional_summary["Region"],

                y=regional_summary["Sales"],

                name="Sales",

                marker_color=PRIMARY_COLOR

            )

        )


        fig.add_trace(

            go.Bar(

                x=regional_summary["Region"],

                y=regional_summary["Gross Profit"],

                name="Gross Profit",

                marker_color=SECONDARY_COLOR

            )

        )


        fig.update_layout(
            barmode="group"
        )


        st.plotly_chart(
            show_chart(fig, 450),
            use_container_width=True
        )


        # ----------------------------------------------------
        # REGIONAL PROFIT MARGIN
        # ----------------------------------------------------

        regional_summary["Profit Margin %"] = np.where(

            regional_summary["Sales"] != 0,

            (
                regional_summary["Gross Profit"] /
                regional_summary["Sales"]
            ) * 100,

            0

        )


        st.markdown("#### Regional Profit Margin")


        fig = px.bar(

            regional_summary,

            x="Region",

            y="Profit Margin %",

            color="Profit Margin %",

            color_continuous_scale="Greens",

            text_auto=".2f"

        )


        st.plotly_chart(
            show_chart(fig, 400),
            use_container_width=True
        )


        # ----------------------------------------------------
        # REGIONAL SUMMARY TABLE
        # ----------------------------------------------------

        st.markdown("#### Regional Summary Table")


        st.dataframe(

            regional_summary.style.format({

                "Sales": "${:,.2f}",

                "Gross Profit": "${:,.2f}",

                "Profit Margin %": "{:.2f}%"

            }),

            use_container_width=True,

            hide_index=True

        )

    else:

        show_empty_message(
            "Required regional analysis columns are missing."
        )


    # --------------------------------------------------------
    # STATE-WISE SALES
    # --------------------------------------------------------

    st.divider()

    st.markdown("#### State-wise Sales Performance")

    if has_columns(
        filtered_df,
        ["State/Province", "Sales"]
    ):

        state_sales = (

            filtered_df

            .groupby("State/Province", as_index=False)

            ["Sales"]

            .sum()

            .sort_values(
                "Sales",
                ascending=False
            )

            .head(15)

        )

        fig = px.bar(

            state_sales,

            x="Sales",

            y="State/Province",

            orientation="h",

            color="Sales",

            color_continuous_scale="Blues"

        )

        fig.update_yaxes(
            autorange="reversed"
        )

        st.plotly_chart(
            show_chart(fig, 500),
            use_container_width=True
        )

    else:

        show_empty_message(
            "State/Province or Sales column is missing."
        )


# ============================================================
# 18. FACTORY ANALYSIS
# ============================================================

with tab5:

    section_heading(
        "🏭 Factory & Location Analysis",
        "Explore available factory coordinates and factory-level performance."
    )


    # --------------------------------------------------------
    # FACTORY LOCATION MAP
    # --------------------------------------------------------

    st.markdown("#### Factory Locations")


    if has_columns(
        filtered_df,
        ["Factory Latitude", "Factory Longitude"]
    ):

        map_data = filtered_df.dropna(

            subset=[
                "Factory Latitude",
                "Factory Longitude"
            ]

        ).copy()


        if not map_data.empty:

            # Validate geographic coordinates
            map_data = map_data[

                map_data["Factory Latitude"].between(
                    -90,
                    90
                )

                &

                map_data["Factory Longitude"].between(
                    -180,
                    180
                )

            ]


            if not map_data.empty:

                hover_columns = [

                    column

                    for column in [
                        "Factory",
                        "Region",
                        "City",
                        "State/Province"
                    ]

                    if column in map_data.columns

                ]


                fig = px.scatter_map(

                    map_data,

                    lat="Factory Latitude",

                    lon="Factory Longitude",

                    hover_name=(

                        "Factory"

                        if "Factory" in map_data.columns

                        else None

                    ),

                    hover_data=hover_columns,

                    color=(

                        "Region"

                        if "Region" in map_data.columns

                        else None

                    ),

                    zoom=2,

                    height=550,

                    map_style="carto-darkmatter"

                )


                fig.update_layout(

                    paper_bgcolor=BACKGROUND_COLOR,

                    font=dict(
                        color=TEXT_COLOR
                    ),

                    margin=dict(
                        l=0,
                        r=0,
                        t=20,
                        b=0
                    )

                )


                st.plotly_chart(

                    fig,

                    use_container_width=True

                )

            else:

                show_empty_message(
                    "Factory coordinates are outside valid geographic ranges."
                )

        else:

            show_empty_message(
                "No valid factory coordinates are available."
            )

    else:

        show_empty_message(
            "Factory Latitude or Factory Longitude is missing."
        )


    st.divider()


    # --------------------------------------------------------
    # FACTORY-WISE PERFORMANCE
    # --------------------------------------------------------

    st.markdown("#### Factory-wise Performance")


    if has_columns(
        filtered_df,
        ["Factory", "Sales", "Gross Profit"]
    ):

        factory_summary = (

            filtered_df

            .groupby("Factory", as_index=False)

            .agg({

                "Sales": "sum",

                "Gross Profit": "sum"

            })

            .sort_values(
                "Sales",
                ascending=False
            )

        )


        fig = px.bar(

            factory_summary,

            x="Factory",

            y="Sales",

            color="Gross Profit",

            color_continuous_scale="Teal"

        )


        st.plotly_chart(

            show_chart(fig, 450),

            use_container_width=True

        )


        st.dataframe(

            factory_summary.style.format({

                "Sales": "${:,.2f}",

                "Gross Profit": "${:,.2f}"

            }),

            use_container_width=True,

            hide_index=True

        )

    else:

        show_empty_message(
            "Factory, Sales or Gross Profit columns are missing."
        )


    # --------------------------------------------------------
    # FACTORY ROUTE INFORMATION
    # --------------------------------------------------------

    st.divider()

    st.markdown("#### Factory Route Information")


    route_columns = [

        column

        for column in [

            "Factory-to-State Route",

            "Factory-to-Region Route"

        ]

        if column in filtered_df.columns

    ]


    if route_columns:

        st.dataframe(

            filtered_df[route_columns].drop_duplicates(),

            use_container_width=True,

            hide_index=True

        )

    else:

        st.info(
            "Factory route information is not available in this dataset."
        )


# ============================================================
# 19. DATA EXPLORER
# ============================================================

with tab6:

    section_heading(
        "📋 Dataset Explorer",
        "Inspect filtered records, dataset structure and data quality."
    )


    # --------------------------------------------------------
    # DATASET SUMMARY
    # --------------------------------------------------------

    data_col1, data_col2, data_col3 = st.columns(3)


    data_col1.metric(
        "Total Rows",
        f"{len(filtered_df):,}"
    )


    data_col2.metric(
        "Total Columns",
        f"{len(filtered_df.columns):,}"
    )


    data_col3.metric(
        "Duplicate Rows",
        f"{filtered_df.duplicated().sum():,}"
    )


    st.divider()


    # --------------------------------------------------------
    # DATA PREVIEW
    # --------------------------------------------------------

    st.markdown("#### Dataset Preview")


    st.dataframe(

        filtered_df,

        use_container_width=True,

        height=500

    )


    # --------------------------------------------------------
    # COLUMN SEARCH
    # --------------------------------------------------------

    st.divider()

    st.markdown("#### Search a Column")


    selected_column = st.selectbox(

        "Select Column",

        options=filtered_df.columns.tolist(),

        key="data_explorer_column"

    )


    if selected_column:

        search_value = st.text_input(
            "Search value",
            placeholder="Enter a value to search..."
        )


        if search_value:

            search_mask = (

                filtered_df[selected_column]

                .astype(str)

                .str.contains(
                    search_value,
                    case=False,
                    na=False
                )

            )


            search_results = filtered_df[
                search_mask
            ]


            st.write(
                f"Matching records: {len(search_results):,}"
            )


            st.dataframe(
                search_results,
                use_container_width=True
            )


    st.divider()


    # --------------------------------------------------------
    # DATA QUALITY ANALYSIS
    # --------------------------------------------------------

    st.markdown("#### Data Quality Summary")


    quality_data = pd.DataFrame({

        "Column": filtered_df.columns,

        "Data Type": [

            str(dtype)

            for dtype in filtered_df.dtypes

        ],

        "Missing Values": (

            filtered_df.isnull().sum().values

        ),

        "Missing Percentage": (

            filtered_df.isnull().mean().values * 100

        ).round(2)

    })


    quality_col1, quality_col2 = st.columns(2)


    with quality_col1:

        st.metric(

            "Total Missing Values",

            f"{filtered_df.isnull().sum().sum():,}"

        )


    with quality_col2:

        st.metric(

            "Duplicate Records",

            f"{filtered_df.duplicated().sum():,}"

        )


    st.dataframe(

        quality_data.style.format({

            "Missing Percentage": "{:.2f}%"

        }),

        use_container_width=True,

        hide_index=True

    )


    # --------------------------------------------------------
    # EXPORT DATASET
    # --------------------------------------------------------

    st.divider()


    st.markdown("#### Download Dataset")


    csv_data = filtered_df.to_csv(
        index=False
    ).encode("utf-8")


    st.download_button(

        label="⬇️ Download Filtered Dataset",

        data=csv_data,

        file_name="nassau_candy_filtered.csv",

        mime="text/csv",

        use_container_width=True

    )


    # --------------------------------------------------------
    # DOWNLOAD DATA QUALITY REPORT
    # --------------------------------------------------------

    quality_csv = quality_data.to_csv(
        index=False
    ).encode("utf-8")


    st.download_button(

        label="⬇️ Download Data Quality Report",

        data=quality_csv,

        file_name="nassau_candy_data_quality.csv",

        mime="text/csv",

        use_container_width=True

    )


# ============================================================
# 20. BUSINESS INSIGHTS
# ============================================================

st.divider()

st.subheader("💡 Quick Business Insights")


insight_col1, insight_col2, insight_col3 = st.columns(3)


with insight_col1:

    if has_columns(
        filtered_df,
        ["Region", "Sales"]
    ):

        region_totals = (

            filtered_df

            .groupby("Region")["Sales"]

            .sum()

        )

        if not region_totals.empty:

            best_region = region_totals.idxmax()

            best_region_sales = region_totals.max()

            st.markdown(
                "#### 🌍 Top Sales Region"
            )

            st.metric(
                best_region,
                format_currency(best_region_sales)
            )

        else:

            st.info("Regional sales data unavailable.")

    else:

        st.info("Regional sales data unavailable.")


with insight_col2:

    if has_columns(
        filtered_df,
        ["Product Name", "Sales"]
    ):

        product_totals = (

            filtered_df

            .groupby("Product Name")["Sales"]

            .sum()

        )

        if not product_totals.empty:

            best_product = product_totals.idxmax()

            best_product_sales = product_totals.max()

            st.markdown(
                "#### 📦 Top Sales Product"
            )

            st.metric(
                best_product[:30],
                format_currency(best_product_sales)
            )

        else:

            st.info("Product sales data unavailable.")

    else:

        st.info("Product sales data unavailable.")


with insight_col3:

    if has_columns(
        filtered_df,
        ["Ship Mode", "Order ID"]
    ):

        mode_totals = (

            filtered_df

            .groupby("Ship Mode")["Order ID"]

            .nunique()

        )

        if not mode_totals.empty:

            popular_mode = mode_totals.idxmax()

            popular_mode_orders = mode_totals.max()

            st.markdown(
                "#### 🚚 Popular Shipping Mode"
            )

            st.metric(
                popular_mode,
                f"{popular_mode_orders:,} Orders"
            )

        else:

            st.info("Shipping mode data unavailable.")

    else:

        st.info("Shipping mode data unavailable.")


# ============================================================
# 21. FINAL FOOTER
# ============================================================



# ============================================================
# END OF DASHBOARD
# ============================================================
