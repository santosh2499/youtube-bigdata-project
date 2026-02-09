import streamlit as st
import pandas as pd

# =========================
# PAGE CONFIGURATION
# =========================
st.set_page_config(
    page_title="YouTube Video Analytics",
    layout="wide"
)

# =========================
# TITLE & DESCRIPTION
# =========================
st.title("📊 YouTube Video Analytics Dashboard")

st.markdown(
    """
    **Big Data Analytics Project**  
    This dashboard visualizes YouTube video statistics processed using  
    **Apache Hadoop (HDFS)** and **Apache Spark**, and presented using **Streamlit**.
    """
)

st.markdown("---")

# =========================
# LOAD DATA (ROBUST CSV HANDLING)
# =========================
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

# =========================
# NORMALIZE COLUMN NAMES
# =========================
top_views.columns = (
    top_views.columns
    .str.strip()
    .str.lower()
)

engagement.columns = (
    engagement.columns
    .str.strip()
    .str.lower()
)

# =========================
# TYPE CONVERSION (SAFE)
# =========================
if "views" in top_views.columns:
    top_views["views"] = pd.to_numeric(top_views["views"], errors="coerce")

if "engagement" in engagement.columns:
    engagement["engagement"] = pd.to_numeric(engagement["engagement"], errors="coerce")

# =========================
# METRICS SECTION
# =========================
st.subheader("📌 Key Insights")

col1, col2, col3 = st.columns(3)

# Total videos
col1.metric(
    label="🎥 Total Videos Analysed",
    value=len(top_views)
)

# Maximum views
max_views = (
    f"{int(top_views['views'].max()):,}"
    if "views" in top_views.columns and top_views["views"].notna().any()
    else "N/A"
)
col2.metric("👀 Maximum Views", max_views)

# Average engagement
avg_engagement = (
    f"{engagement['engagement'].mean():.4f}"
    if "engagement" in engagement.columns and engagement["engagement"].notna().any()
    else "N/A"
)
col3.metric("💡 Average Engagement", avg_engagement)

st.markdown("---")

# =========================
# TOP VIDEOS BY VIEWS
# =========================
st.subheader("🔥 Top 10 YouTube Videos by Views")

if "views" in top_views.columns:
    st.dataframe(
        top_views.sort_values(by="views", ascending=False),
        use_container_width=True
    )
else:
    st.warning("Views column not found in Top Views dataset.")

# =========================
# BAR CHART
# =========================
st.subheader("📈 Views Comparison (Top Videos)")

if "views" in top_views.columns and "title" in top_views.columns:
    chart_data = top_views.set_index("title")["views"]
    st.bar_chart(chart_data)
else:
    st.warning("Required columns not found for chart visualization.")

st.markdown("---")

# =========================
# ENGAGEMENT ANALYSIS
# =========================
st.subheader("💬 Videos with Highest Engagement")

if "engagement" in engagement.columns:
    st.dataframe(
        engagement.sort_values(by="engagement", ascending=False).head(10),
        use_container_width=True
    )
else:
    st.warning("Engagement column not found in Engagement dataset.")

st.markdown("---")

# =========================
# FOOTER
# =========================
st.caption(
    "📚 Academic Big Data Project | Hadoop + Spark + Streamlit"
)

