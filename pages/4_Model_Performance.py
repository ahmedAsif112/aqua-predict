
import streamlit as st

# =========================================
# PAGE CONFIGURATION
# =========================================

st.set_page_config(
    page_title="Model Performance | AquaPredict",
    page_icon="🎯",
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

.metric-card {
    background: #0B1F38;
    border: 1px solid #164568;
    border-radius: 15px;
    padding: 20px;
    min-height: 135px;
}

.metric-label {
    color: #A8BED4;
    font-size: 14px;
}

.metric-value {
    color: #00D9FF;
    font-size: 25px;
    font-weight: 800;
    margin-top: 15px;
}

.info-card {
    background: #0B1F38;
    border: 1px solid #164568;
    border-radius: 15px;
    padding: 22px;
    min-height: 190px;
}

.info-card h3 {
    color: #00D9FF;
    font-size: 19px;
}

.info-card p {
    color: #C5D8EA;
    line-height: 1.7;
}

.placeholder {
    background: #102A45;
    border: 1px dashed #1677A8;
    border-radius: 12px;
    padding: 35px 15px;
    text-align: center;
    color: #A8BED4;
    min-height: 150px;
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
    Model <span class="gradient-text">Performance</span>
</div>

<div class="subtitle">
    Evaluate the performance of the KNN machine learning model.
</div>
""", unsafe_allow_html=True)

# =========================================
# MODEL INTRODUCTION
# =========================================

st.html("""
<div class="info-card">
    <span class="status">MODEL EVALUATION MODULE</span>

    <h3>🎯 K-Nearest Neighbors (KNN)</h3>

    <p>
        This section evaluates the trained KNN classifier
        using standard machine learning evaluation metrics.
        Performance results will be calculated using the
        actual test dataset after model integration.
    </p>

    <p>
        <b>Model Type:</b> Supervised Machine Learning
        &nbsp; | &nbsp;
        <b>Problem:</b> Binary Classification
    </p>
</div>
""")

# =========================================
# PERFORMANCE METRICS
# =========================================

st.markdown(
    '<div class="section-title">📊 Evaluation Metrics</div>',
    unsafe_allow_html=True
)

metrics = [
    ("🎯 Accuracy", "Pending"),
    ("🔍 Precision", "Pending"),
    ("📈 Recall", "Pending"),
    ("⚖️ F1-Score", "Pending")
]

cols = st.columns(4)

for col, (label, value) in zip(cols, metrics):
    with col:
        st.html(f"""
        <div class="metric-card">
            <div class="metric-label">{label}</div>
            <div class="metric-value">{value}</div>
        </div>
        """)

# =========================================
# METRIC EXPLANATIONS
# =========================================

st.markdown(
    '<div class="section-title">🧠 Understanding Evaluation Metrics</div>',
    unsafe_allow_html=True
)

metric_info = [
    (
        "🎯 Accuracy",
        "Measures the proportion of all correct predictions."
    ),
    (
        "🔍 Precision",
        "Measures how many positive predictions were correct."
    ),
    (
        "📈 Recall",
        "Measures how many actual positive samples were identified."
    ),
    (
        "⚖️ F1-Score",
        "Represents the harmonic mean of precision and recall."
    )
]

cols = st.columns(2)

for i, (title, description) in enumerate(metric_info):
    with cols[i % 2]:
        st.html(f"""
        <div class="info-card">
            <h3>{title}</h3>
            <p>{description}</p>
        </div>
        """)

# =========================================
# CONFUSION MATRIX
# =========================================

st.markdown(
    '<div class="section-title">🔢 Confusion Matrix</div>',
    unsafe_allow_html=True
)

st.html("""
<div class="placeholder">
    <div style="font-size:35px;">📊</div>
    <h3 style="color:#00D9FF;">Confusion Matrix</h3>
    <p>
        True Positive, True Negative,
        False Positive and False Negative values
        will appear after model evaluation.
    </p>
</div>
""")

# =========================================
# CLASSIFICATION REPORT
# =========================================

st.markdown(
    '<div class="section-title">📋 Classification Report</div>',
    unsafe_allow_html=True
)

st.html("""
<div class="placeholder">
    <div style="font-size:35px;">📑</div>
    <h3 style="color:#00D9FF;">Classification Report</h3>
    <p>
        Class-wise precision, recall, F1-score
        and support will be displayed here
        using the actual trained model.
    </p>
</div>
""")

# =========================================
# MODEL INFORMATION
# =========================================

st.markdown(
    '<div class="section-title">⚙️ Model Information</div>',
    unsafe_allow_html=True
)

left, right = st.columns(2)

with left:
    st.html("""
    <div class="info-card">
        <h3>🤖 Algorithm Details</h3>
        <p><b>Algorithm:</b> K-Nearest Neighbors</p>
        <p><b>Learning Type:</b> Supervised Learning</p>
        <p><b>Task:</b> Binary Classification</p>
        <p><b>Dataset:</b> Water Potability</p>
    </div>
    """)

with right:
    st.html("""
    <div class="info-card">
        <h3>🔬 Evaluation Process</h3>
        <p>01 — Load trained KNN model</p>
        <p>02 — Load test dataset</p>
        <p>03 — Generate model predictions</p>
        <p>04 — Calculate evaluation metrics</p>
        <p>05 — Display actual results</p>
    </div>
    """)

# =========================================
# FOOTER
# =========================================

st.divider()

st.markdown("""
<p style="text-align:center;color:#7893AA;font-size:13px;">
    AquaPredict | KNN Model Performance Evaluation
</p>
""", unsafe_allow_html=True)
