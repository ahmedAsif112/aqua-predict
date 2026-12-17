
import streamlit as st

# =========================================
# PAGE CONFIGURATION
# =========================================

st.set_page_config(
    page_title="Visualizations | AquaPredict",
    page_icon="📈",
    layout="wide"
)

# =========================================
# DARK NAVY AI THEME
# =========================================

st.html("""
<style>
.stApp {
    background: linear-gradient(135deg, #061426, #091B32);
    color: #F1F5F9;
}

[data-testid="stSidebar"] {
    background: #07172B;
    border-right: 1px solid #164568;
}

.block-container {
    padding-top: 4rem;
    max-width: 1450px;
}

.page-title {
    font-size: 34px;
    font-weight: 800;
    color: white;
}

.gradient-text {
    background: linear-gradient(90deg, #00D9FF, #2684FF);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}

.subtitle {
    color: #A8BED4;
    font-size: 15px;
    margin-bottom: 25px;
}

.section-title {
    color: #00D9FF;
    font-size: 21px;
    font-weight: 750;
    margin: 22px 0 15px 0;
}

.info-card {
    background: #0B1F38;
    border: 1px solid #164568;
    border-radius: 15px;
    padding: 22px;
    min-height: 150px;
}

.info-card h3 {
    color: #00D9FF;
    font-size: 19px;
}

.info-card p {
    color: #C5D8EA;
    line-height: 1.7;
}

.chart-placeholder {
    background: #102A45;
    border: 1px dashed #1677A8;
    border-radius: 14px;
    padding: 35px 15px;
    text-align: center;
    min-height: 170px;
}

.chart-placeholder h3 {
    color: #00D9FF;
}

.chart-placeholder p {
    color: #A8BED4;
}

.status {
    display: inline-block;
    padding: 7px 13px;
    background: #173750;
    color: #00D9FF;
    border-radius: 20px;
    font-size: 12px;
    font-weight: 700;
}

footer {
    visibility: hidden;
}
</style>
""")

# =========================================
# HEADER
# =========================================

st.markdown("""
<div class="page-title">
    Data <span class="gradient-text">Visualizations</span>
</div>

<div class="subtitle">
    Explore water-quality data through interactive charts
    and graphical representations.
</div>
""", unsafe_allow_html=True)

# =========================================
# INTRODUCTION
# =========================================

st.html("""
<div class="info-card">
    <span class="status">DATA VISUALIZATION MODULE</span>
    <h3>📈 Water Quality Analytics</h3>
    <p>
        Visualize the Water Potability dataset using charts,
        distributions and correlation analysis. These
        visualizations will help understand patterns and
        relationships among water-quality parameters.
    </p>
</div>
""")

# =========================================
# CHART 1: POTABILITY DISTRIBUTION
# =========================================

st.markdown(
    '<div class="section-title">🎯 Potability Distribution</div>',
    unsafe_allow_html=True
)

st.html("""
<div class="chart-placeholder">
    <div style="font-size:40px;">📊</div>
    <h3>Potable vs Not Potable</h3>
    <p>
        Class distribution chart will be generated
        from the actual dataset.
    </p>
</div>
""")

# =========================================
# CHART 2: FEATURE DISTRIBUTIONS
# =========================================

st.markdown(
    '<div class="section-title">🧪 Water Parameter Distributions</div>',
    unsafe_allow_html=True
)

features = [
    "pH",
    "Hardness",
    "Solids",
    "Chloramines",
    "Sulfate",
    "Conductivity",
    "Organic Carbon",
    "Trihalomethanes",
    "Turbidity"
]

for start in range(0, len(features), 3):

    cols = st.columns(3)

    for col, feature in zip(
        cols,
        features[start:start + 3]
    ):
        with col:
            st.html(f"""
            <div class="chart-placeholder">
                <div style="font-size:30px;">📈</div>
                <h3>{feature}</h3>
                <p>Distribution chart pending dataset integration.</p>
            </div>
            """)

# =========================================
# CHART 3: CORRELATION HEATMAP
# =========================================

st.markdown(
    '<div class="section-title">🔗 Feature Correlation Heatmap</div>',
    unsafe_allow_html=True
)

st.html("""
<div class="chart-placeholder">
    <div style="font-size:40px;">🌐</div>
    <h3>Correlation Analysis</h3>
    <p>
        A feature correlation heatmap will be generated
        using the real dataset.
    </p>
</div>
""")

# =========================================
# CHART 4: FEATURE COMPARISON
# =========================================

st.markdown(
    '<div class="section-title">⚖️ Feature Comparison</div>',
    unsafe_allow_html=True
)

st.html("""
<div class="chart-placeholder">
    <div style="font-size:40px;">📉</div>
    <h3>Water Parameter Comparison</h3>
    <p>
        Comparative visualizations will be displayed
        after loading the dataset.
    </p>
</div>
""")

# =========================================
# VISUALIZATION INFORMATION
# =========================================

st.markdown(
    '<div class="section-title">💡 Visualization Information</div>',
    unsafe_allow_html=True
)

left, right = st.columns(2)

with left:
    st.html("""
    <div class="info-card">
        <h3>📊 Statistical Charts</h3>
        <p>• Histograms</p>
        <p>• Distribution plots</p>
        <p>• Bar charts</p>
        <p>• Comparative charts</p>
    </div>
    """)

with right:
    st.html("""
    <div class="info-card">
        <h3>🔬 Analytical Charts</h3>
        <p>• Correlation heatmap</p>
        <p>• Feature relationships</p>
        <p>• Class comparison</p>
        <p>• Statistical patterns</p>
    </div>
    """)

# =========================================
# FOOTER
# =========================================

st.divider()

st.markdown("""
<p style="text-align:center;color:#7893AA;font-size:13px;">
    AquaPredict | Data Visualization Module
</p>
""", unsafe_allow_html=True)
