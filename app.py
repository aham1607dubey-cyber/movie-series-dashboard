import pandas as pd
import streamlit as st
import plotly.express as px

# =========================================================
# PAGE SETUP
# =========================================================

st.set_page_config(
    page_title="Movie & Series Dashboard",
    page_icon="🎬",
    layout="wide"
)

# =========================================================
# LOAD DATA
# =========================================================
try:
    df=pd.read_csv("netflix_titles.csv")
except FileNotFoundError:
    try:
        df = pd.read_csv("netflix_titles.csv")
    except FileNotFoundError:
        st.error("❌ netflix_titles.csv file nahi mili.")
        st.stop()

# Clean data
df = df.drop_duplicates().copy()
df = df.fillna("Unknown")

# =========================================================
# COLOURFUL UI
# =========================================================

st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Montserrat:wght@400;500;600;700;800;900&display=swap');

* {
    font-family: 'Montserrat', sans-serif;
}

/* ================= BACKGROUND ================= */

.stApp {
    background:
        radial-gradient(
            circle at 5% 10%,
            rgba(255, 0, 90, 0.35),
            transparent 25%
        ),
        radial-gradient(
            circle at 95% 10%,
            rgba(0, 150, 255, 0.40),
            transparent 28%
        ),
        radial-gradient(
            circle at 85% 90%,
            rgba(150, 0, 255, 0.35),
            transparent 25%
        ),
        radial-gradient(
            circle at 10% 90%,
            rgba(0, 220, 180, 0.25),
            transparent 25%
        ),
        linear-gradient(
            135deg,
            #070712,
            #101025,
            #080816
        );

    color: white;
}

/* ================= MAIN AREA ================= */

.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
    max-width: 1500px;
}

/* ================= SIDEBAR ================= */

section[data-testid="stSidebar"] {
    background:
        linear-gradient(
            180deg,
            #090914,
            #15102b,
            #090914
        ) !important;

    border-right: 1px solid rgba(0, 200, 255, 0.25);
}

section[data-testid="stSidebar"] h1,
section[data-testid="stSidebar"] h2,
section[data-testid="stSidebar"] h3 {
    color: white !important;
}

section[data-testid="stSidebar"] label {
    color: #eeeeee !important;
    font-weight: 600 !important;
}

/* ================= SELECT BOX ================= */

div[data-baseweb="select"] > div {
    background: rgba(20, 20, 40, 0.90) !important;
    color: white !important;

    border: 1px solid rgba(0, 200, 255, 0.45) !important;
    border-radius: 12px !important;
}

/* ================= TITLE ================= */

.main-title {
    font-size: 48px;
    font-weight: 900;
    color: white;

    margin-bottom: 5px;

    text-shadow:
        0 0 10px rgba(255, 0, 100, 0.8),
        0 0 25px rgba(0, 150, 255, 0.6);
}

.main-title span {
    color: #ff3b8d;
}

.subtitle {
    color: #bfc3d9;
    font-size: 16px;
    margin-bottom: 30px;
}

/* ================= SECTION TITLE ================= */

.section-title {
    font-size: 26px;
    font-weight: 800;
    color: white;
    margin-top: 35px;
    margin-bottom: 15px;
}

.section-title span {
    color: #00d9ff;
}

/* ================= METRIC CARDS ================= */

div[data-testid="stMetric"] {
    background:
        linear-gradient(
            145deg,
            rgba(30, 30, 60, 0.95),
            rgba(10, 10, 25, 0.90)
        );

    border-radius: 20px;

    padding: 20px;

    border: 1px solid rgba(255,255,255,0.12);

    box-shadow:
        0 10px 30px rgba(0,0,0,0.35),
        0 0 20px rgba(0,150,255,0.08);

    transition: 0.3s;
}

div[data-testid="stMetric"]:hover {
    transform: translateY(-5px);

    border-color: rgba(0,220,255,0.6);

    box-shadow:
        0 15px 35px rgba(0,0,0,0.5),
        0 0 25px rgba(0,200,255,0.25);
}

div[data-testid="stMetricLabel"] {
    color: #bfc3d9 !important;
    font-weight: 600 !important;
}

div[data-testid="stMetricValue"] {
    color: white !important;
    font-weight: 900 !important;
}

/* ================= SEARCH ================= */

.stTextInput input {
    background: rgba(10, 10, 25, 0.90) !important;
    color: white !important;

    border: 1px solid rgba(0, 200, 255, 0.45) !important;

    border-radius: 14px !important;
}

.stTextInput input:focus {
    border-color: #ff2f92 !important;

    box-shadow:
        0 0 15px rgba(255, 0, 120, 0.35) !important;
}

/* ================= TABLE ================= */

[data-testid="stDataFrame"] {
    border-radius: 18px !important;

    overflow: hidden;

    border: 1px solid rgba(0,200,255,0.25) !important;

    box-shadow:
        0 10px 30px rgba(0,0,0,0.35);
}

/* ================= CHART BOX ================= */

div[data-testid="stPlotlyChart"] {
    background:
        rgba(10, 10, 25, 0.70);

    border-radius: 18px;

    border: 1px solid rgba(255,255,255,0.10);

    padding: 8px;

    box-shadow:
        0 10px 30px rgba(0,0,0,0.30);
}

/* ================= DOWNLOAD BUTTON ================= */

.stDownloadButton button {
    background:
        linear-gradient(
            90deg,
            #ff176f,
            #8b2cff,
            #009dff
        ) !important;

    color: white !important;

    border: none !important;

    border-radius: 12px !important;

    font-weight: 800 !important;

    padding: 12px 25px !important;

    box-shadow:
        0 0 20px rgba(255,0,120,0.25);
}

.stDownloadButton button:hover {
    transform: translateY(-2px);

    box-shadow:
        0 0 30px rgba(0,180,255,0.35);
}

/* ================= INFO BOX ================= */

[data-testid="stAlert"] {
    background:
        linear-gradient(
            135deg,
            rgba(255,0,100,0.20),
            rgba(0,150,255,0.20)
        ) !important;

    border-radius: 15px !important;
}

/* ================= FOOTER ================= */

.footer {
    text-align: center;

    margin-top: 50px;

    padding: 25px;

    color: #8e93aa;

    border-top: 1px solid rgba(255,255,255,0.10);
}

.footer span {
    color: #ff3b8d;
    font-weight: 800;
}

</style>
""", unsafe_allow_html=True)


# =========================================================
# HEADER
# =========================================================

st.markdown("""
<div class="main-title">
🎬 <span>Movie & Series</span> Dashboard
</div>

<div class="subtitle">
Explore movies and TV shows with interactive filters,
colourful charts and powerful data analysis.
</div>
""", unsafe_allow_html=True)


# =========================================================
# SIDEBAR FILTERS
# =========================================================

st.sidebar.markdown("## 🎛️ FILTERS")

country_list = sorted(
    df["country"].dropna().astype(str).unique().tolist()
)

genre_list = sorted(
    df["listed_in"].dropna().astype(str).unique().tolist()
)

rating_list = sorted(
    df["rating"].dropna().astype(str).unique().tolist()
)

year_list = sorted(
    df["release_year"].dropna().unique().tolist()
)

country = st.sidebar.selectbox(
    "🌍 Select Country",
    ["All"] + country_list
)

genre = st.sidebar.selectbox(
    "🎭 Select Genre",
    ["All"] + genre_list
)

year = st.sidebar.selectbox(
    "📅 Select Year",
    ["All"] + year_list
)

rating = st.sidebar.selectbox(
    "⭐ Select Rating",
    ["All"] + rating_list
)


# =========================================================
# FILTER DATA
# =========================================================

filtered_df = df.copy()

if country != "All":
    filtered_df = filtered_df[
        filtered_df["country"].astype(str) == country
    ]

if genre != "All":
    filtered_df = filtered_df[
        filtered_df["listed_in"].astype(str) == genre
    ]

if year != "All":
    filtered_df = filtered_df[
        filtered_df["release_year"] == year
    ]

if rating != "All":
    filtered_df = filtered_df[
        filtered_df["rating"].astype(str) == rating
    ]


# =========================================================
# SEARCH
# =========================================================

st.markdown(
    '<div class="section-title">🔍 <span>SEARCH</span></div>',
    unsafe_allow_html=True
)

search = st.text_input(
    "Search Movie or TV Show",
    placeholder="Type a title..."
)

if search:
    filtered_df = filtered_df[
        filtered_df["title"]
        .astype(str)
        .str.contains(
            search,
            case=False,
            na=False
        )
    ]


# =========================================================
# OVERVIEW
# =========================================================

st.markdown(
    '<div class="section-title">✨ <span>OVERVIEW</span></div>',
    unsafe_allow_html=True
)

total_movies = (
    filtered_df["type"]
    .astype(str)
    .eq("Movie")
    .sum()
)

total_tv = (
    filtered_df["type"]
    .astype(str)
    .eq("TV Show")
    .sum()
)

total_country = filtered_df["country"].nunique()

total_genre = filtered_df["listed_in"].nunique()


col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        "🎬 MOVIES",
        total_movies
    )

with col2:
    st.metric(
        "📺 TV SHOWS",
        total_tv
    )

with col3:
    st.metric(
        "🌍 COUNTRIES",
        total_country
    )

with col4:
    st.metric(
        "🎭 GENRES",
        total_genre
    )


# =========================================================
# CHART 1 - MOVIES VS TV SHOWS
# =========================================================

st.markdown(
    '<div class="section-title">📊 <span>CONTENT TYPE</span></div>',
    unsafe_allow_html=True
)

type_count = filtered_df["type"].value_counts()

fig_type = px.pie(
    values=type_count.values,
    names=type_count.index,
    title="Movies vs TV Shows",
    hole=0.45,
    color_discrete_sequence=[
        "#ff3b8d",
        "#00d9ff"
    ]
)

fig_type.update_layout(
    paper_bgcolor="rgba(0,0,0,0)",
    plot_bgcolor="rgba(0,0,0,0)",
    font_color="white",
    title_font_color="white"
)

st.plotly_chart(
    fig_type,
    use_container_width=True
)


# =========================================================
# TWO CHARTS
# =========================================================

col1, col2 = st.columns(2)


# =========================================================
# TOP COUNTRIES
# =========================================================

country_count = (
    filtered_df["country"]
    .astype(str)
    .value_counts()
    .head(10)
    .reset_index()
)

country_count.columns = [
    "Country",
    "Count"
]

fig_country = px.bar(
    country_count,
    x="Country",
    y="Count",
    title="🌍 Top 10 Countries",
    text="Count",
    color="Count",
    color_continuous_scale=[
        "#ff176f",
        "#8b2cff",
        "#009dff"
    ]
)

fig_country.update_layout(
    paper_bgcolor="rgba(0,0,0,0)",
    plot_bgcolor="rgba(0,0,0,0)",
    font_color="white",
    showlegend=False
)

fig_country.update_traces(
    textposition="outside"
)

with col1:
    st.plotly_chart(
        fig_country,
        use_container_width=True
    )


# =========================================================
# TOP GENRES
# =========================================================

genre_count = (
    filtered_df["listed_in"]
    .astype(str)
    .value_counts()
    .head(10)
    .reset_index()
)

genre_count.columns = [
    "Genre",
    "Count"
]

fig_genre = px.bar(
    genre_count,
    x="Genre",
    y="Count",
    title="🎭 Top 10 Genres",
    text="Count",
    color="Count",
    color_continuous_scale=[
        "#00d9ff",
        "#8b2cff",
        "#ff3b8d"
    ]
)

fig_genre.update_layout(
    paper_bgcolor="rgba(0,0,0,0)",
    plot_bgcolor="rgba(0,0,0,0)",
    font_color="white",
    showlegend=False,
    xaxis_tickangle=-40
)

fig_genre.update_traces(
    textposition="outside"
)

with col2:
    st.plotly_chart(
        fig_genre,
        use_container_width=True
    )


# =========================================================
# RELEASE YEAR CHART
# =========================================================

st.markdown(
    '<div class="section-title">📈 <span>RELEASE TREND</span></div>',
    unsafe_allow_html=True
)

year_count = (
    filtered_df["release_year"]
    .value_counts()
    .sort_index()
    .reset_index()
)

year_count.columns = [
    "Year",
    "Count"
]

fig_year = px.line(
    year_count,
    x="Year",
    y="Count",
    title="Content Released by Year",
    markers=True
)

fig_year.update_traces(
    line_width=4,
    line_color="#00d9ff",
    marker_size=8
)

fig_year.update_layout(
    paper_bgcolor="rgba(0,0,0,0)",
    plot_bgcolor="rgba(0,0,0,0)",
    font_color="white"
)

st.plotly_chart(
    fig_year,
    use_container_width=True
)


# =========================================================
# DOWNLOAD
# =========================================================

st.markdown(
    '<div class="section-title">📥 <span>DOWNLOAD DATA</span></div>',
    unsafe_allow_html=True
)

csv = filtered_df.to_csv(
    index=False
).encode("utf-8")

st.download_button(
    label="📥 Download Filtered Data",
    data=csv,
    file_name="filtered_movie_series_data.csv",
    mime="text/csv"
)


# =========================================================
# DATASET
# =========================================================

st.markdown(
    '<div class="section-title">📋 <span>FILTERED DATASET</span></div>',
    unsafe_allow_html=True
)

st.dataframe(
    filtered_df,
    use_container_width=True,
    height=450
)


# =========================================================
# SIDEBAR INFO
# =========================================================

st.sidebar.markdown("---")

st.sidebar.info(
    """
🎬 **Movie & Series Dashboard**

Created by: **Aham Dubey**

**Tech Stack**

🐍 Python  
🐼 Pandas  
📊 Plotly  
⚡ Streamlit
"""
)


# =========================================================
# FOOTER
# =========================================================

st.markdown("""
<div class="footer">
Made with ❤️ using <span>Python • Pandas • Plotly • Streamlit</span>
</div>
""", unsafe_allow_html=True)