import streamlit as st
import pandas as pd
import altair as alt

# =====================================
# PAGE CONFIGURATION
# =====================================
st.set_page_config(
    page_title="YouTube Video Analytics",
    layout="wide",
    page_icon="📊"
)

# =====================================
# TITLE
# =====================================
st.title("📊 YouTube Video Analytics Dashboard")

st.markdown("""
This dashboard presents analytics results generated using:

- **Apache Hadoop (HDFS)** for distributed storage  
- **Apache Spark** for distributed data processing  
- **Streamlit** for visualization  

The dataset contains trending YouTube video statistics including views, likes and comments.
""")

st.markdown("---")

# =====================================
# LOAD DATA
# =====================================
@st.cache_data
def load_data():
    top_views = pd.read_csv(
        "youtube_ui_data/top_views.csv",
        engine="python",
        quoting=3,
        on_bad_lines="skip"
    )

    engagement = pd.read_csv(
        "youtube_ui_data/engagement.csv",
        engine="python",
        quoting=3,
        on_bad_lines="skip"
    )

    # Normalize columns
    top_views.columns = top_views.columns.str.strip().str.lower()
    engagement.columns = engagement.columns.str.strip().str.lower()

    return top_views, engagement


top_views, engagement = load_data()

# =====================================
# CLEAN DATA
# =====================================
if "views" in top_views.columns:
    top_views["views"] = pd.to_numeric(top_views["views"], errors="coerce")

if "engagement" in engagement.columns:
    engagement["engagement"] = pd.to_numeric(engagement["engagement"], errors="coerce")

# =====================================
# METRICS
# =====================================
st.subheader("📌 Key Insights")

col1, col2, col3 = st.columns(3)

total_videos = len(top_views)

max_views = (
    int(top_views["views"].max())
    if "views" in top_views.columns and top_views["views"].notna().any()
    else None
)

avg_engagement = (
    engagement["engagement"].mean()
    if "engagement" in engagement.columns and engagement["engagement"].notna().any()
    else None
)

col1.metric("🎥 Videos Analysed", total_videos)

col2.metric(
    "👀 Maximum Views",
    f"{max_views:,}" if max_views else "N/A"
)

col3.metric(
    "💡 Avg Engagement",
    f"{avg_engagement:.4f}" if avg_engagement else "N/A"
)

st.markdown("---")

# =====================================
# TOP VIEWS TABLE
# =====================================
st.subheader("🔥 Top 10 YouTube Videos by Views")

if "views" in top_views.columns:

    sorted_views = top_views.sort_values(
        by="views",
        ascending=False
    ).head(10)

    st.dataframe(
        sorted_views,
        use_container_width=True
    )

else:
    st.warning("Views column not found in dataset.")

# =====================================
# BAR CHART
# =====================================
st.subheader("📈 Top Videos by Views")

if "views" in top_views.columns and "title" in top_views.columns:

    chart_data = top_views.sort_values(
        by="views",
        ascending=False
    ).head(10)

    chart = alt.Chart(chart_data).mark_bar().encode(
        x=alt.X("views:Q", title="Views"),
        y=alt.Y("title:N", sort="-x", title="Video Title"),
        tooltip=["title", "views"]
    ).properties(
        height=400
    )

    st.altair_chart(chart, use_container_width=True)

else:
    st.warning("Required columns not available for chart.")

st.markdown("---")

# =====================================
# ENGAGEMENT ANALYSIS
# =====================================
st.subheader("💬 Top Videos by Engagement")

if "engagement" in engagement.columns:

    top_engagement = engagement.sort_values(
        by="engagement",
        ascending=False
    ).head(10)

    st.dataframe(
        top_engagement,
        use_container_width=True
    )

    # Engagement Chart
    chart2 = alt.Chart(top_engagement).mark_bar(color="orange").encode(
        x=alt.X("engagement:Q", title="Engagement Score"),
        y=alt.Y("title:N", sort="-x", title="Video Title"),
        tooltip=["title", "engagement"]
    ).properties(
        height=400
    )

    st.altair_chart(chart2, use_container_width=True)

else:
    st.warning("Engagement column not found.")

st.markdown("---")

# =====================================
# FOOTER
# =====================================
st.caption(
"""
📚 **Academic Big Data Project**

Pipeline Implemented:

Dataset → **HDFS Storage** → **Spark Distributed Analytics** → **Streamlit Visualization**

Author: **Santosh Kumar**
"""
)
