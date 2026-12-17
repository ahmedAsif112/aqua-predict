
import streamlit as st

# =========================================
# PAGE TITLE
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
    max-width: 1400px;
}

.page-title {
    color: #FFFFFF;
    font-size: 34px;
    font-weight: 800;
}

.gradient-text {
    background: linear-gradient(90deg, #00D9FF, #2684FF);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}

.page-subtitle {
    color: #A8BED4;
    font-size: 16px;
    margin-bottom: 25px;
}

.prediction-card {
    background: linear-gradient(110deg, #0B2948, #0D3655);
    border: 1px solid #087EA4;
    border-radius: 16px;
    padding: 24px;
    margin-bottom: 25px;
}

.prediction-card h3 {
    color: #00D9FF;
}

.prediction-card p {
    color: #C5E9F8;
    line-height: 1.7;
}

.section-heading {
    color: #00D9FF;
    font-size: 21px;
    font-weight: 750;
    margin: 15px 0;
}

div.stButton > button,
div.stFormSubmitButton > button {
    background: linear-gradient(90deg, #00C8E8, #1677FF);
    color: #041426;
    border: none;
    border-radius: 10px;
    font-weight: 750;
    min-height: 43px;
}

div.stButton > button:hover,
div.stFormSubmitButton > button:hover {
    border: 1px solid #00D9FF;
    color: white;
}

[data-testid="stForm"] {
    background: #0B1F38;
    border: 1px solid #164568;
    border-radius: 16px;
    padding: 22px;
}

div[data-baseweb="input"] {
    background-color: #102A45;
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
    Water Quality <span class="gradient-text">Prediction</span>
</div>

<div class="page-subtitle">
    Enter the nine water-quality parameters to assess
    water potability using the KNN machine learning model.
</div>
""", unsafe_allow_html=True)

# =========================================
# INTRODUCTION
# =========================================

st.html("""
<div class="prediction-card">
    <h3>💧 Water Potability Assessment</h3>
    <p>
        Provide the water sample measurements below.
        The application will use the trained K-Nearest
        Neighbors (KNN) model to classify water as
        Potable or Not Potable after model integration.
    </p>
    <p>
        <b>Algorithm:</b> K-Nearest Neighbors (KNN)
        &nbsp; | &nbsp;
        <b>Input Features:</b> 9
    </p>
</div>
""")

# =========================================
# INPUT PARAMETERS
# =========================================

st.markdown(
    '<div class="section-heading">🧪 Enter Water Quality Parameters</div>',
    unsafe_allow_html=True
)

# =========================================
# CLEAR ALL BUTTON
# =========================================

parameter_keys = [
    "ph",
    "hardness",
    "solids",
    "chloramines",
    "sulfate",
    "conductivity",
    "organic_carbon",
    "trihalomethanes",
    "turbidity"
]

if st.button("🗑️ Clear All Fields"):
    for key in parameter_keys:
        st.session_state.pop(key, None)
    st.rerun()

# =========================================
# PREDICTION FORM
# =========================================

with st.form("water_prediction_form"):

    st.markdown("#### Water Sample Measurements")

    col1, col2, col3 = st.columns(3)

    with col1:
        ph = st.number_input(
            "pH",
            min_value=0.0,
            max_value=14.0,
            value=None,
            step=0.1,
            format="%.2f",
            placeholder="Enter pH value",
            key="ph",
            help="Enter the measured pH of the water sample."
        )

        hardness = st.number_input(
            "Hardness",
            min_value=0.0,
            value=None,
            step=0.1,
            format="%.2f",
            placeholder="Enter hardness",
            key="hardness"
        )

        solids = st.number_input(
            "Solids",
            min_value=0.0,
            value=None,
            step=0.1,
            format="%.2f",
            placeholder="Enter solids",
            key="solids"
        )

    with col2:
        chloramines = st.number_input(
            "Chloramines",
            min_value=0.0,
            value=None,
            step=0.1,
            format="%.2f",
            placeholder="Enter chloramines",
            key="chloramines"
        )

        sulfate = st.number_input(
            "Sulfate",
            min_value=0.0,
            value=None,
            step=0.1,
            format="%.2f",
            placeholder="Enter sulfate",
            key="sulfate"
        )

        conductivity = st.number_input(
            "Conductivity",
            min_value=0.0,
            value=None,
            step=0.1,
            format="%.2f",
            placeholder="Enter conductivity",
            key="conductivity"
        )

    with col3:
        organic_carbon = st.number_input(
            "Organic Carbon",
            min_value=0.0,
            value=None,
            step=0.1,
            format="%.2f",
            placeholder="Enter organic carbon",
            key="organic_carbon"
        )

        trihalomethanes = st.number_input(
            "Trihalomethanes",
            min_value=0.0,
            value=None,
            step=0.1,
            format="%.2f",
            placeholder="Enter trihalomethanes",
            key="trihalomethanes"
        )

        turbidity = st.number_input(
            "Turbidity",
            min_value=0.0,
            value=None,
            step=0.1,
            format="%.2f",
            placeholder="Enter turbidity",
            key="turbidity"
        )

    st.write("")

    submitted = st.form_submit_button(
        "🔍 Predict Water Quality",
        use_container_width=True
    )

# =========================================
# PREDICTION STATUS
# =========================================

if submitted:

    values = [
        ph,
        hardness,
        solids,
        chloramines,
        sulfate,
        conductivity,
        organic_carbon,
        trihalomethanes,
        turbidity
    ]

    if any(value is None for value in values):

        st.warning(
            "Please enter all nine water-quality parameters."
        )

    else:

        st.info(
            "All nine inputs have been received successfully. "
            "The trained KNN model and preprocessing pipeline "
            "will be connected in the next integration stage."
        )

# =========================================
# RESULT PLACEHOLDER
# =========================================

st.write("")

st.markdown(
    '<div class="section-heading">📊 Prediction Result</div>',
    unsafe_allow_html=True
)

st.html("""
<div class="prediction-card">
    <h3>🤖 Model Prediction</h3>
    <p>
        Your water quality prediction will appear here
        after integration of the trained KNN model.
    </p>
    <p style="color:#829DB7;">
        Model status: Awaiting integration
    </p>
</div>
""")

# =========================================
# FOOTER
# =========================================

st.divider()

st.markdown("""
<p style="text-align:center; color:#7893AA; font-size:13px;">
    AquaPredict | Water Quality Prediction Using Machine Learning
</p>
""", unsafe_allow_html=True)
