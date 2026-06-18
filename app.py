import streamlit as st

from src.config import MODEL_PATH
from src.predict import predict_price


st.set_page_config(page_title="House Price Predictor", layout="wide")

st.markdown(
    """
    <style>
        :root {
            --ink: #172026;
            --muted: #61707d;
            --panel: rgba(255, 255, 255, 0.92);
            --line: rgba(23, 32, 38, 0.12);
            --blue: #246bfe;
            --green: #0f9f7a;
            --coral: #f26b4f;
        }

        .stApp {
            background:
                radial-gradient(circle at top left, rgba(36, 107, 254, 0.16), transparent 30rem),
                radial-gradient(circle at bottom right, rgba(15, 159, 122, 0.16), transparent 28rem),
                linear-gradient(135deg, #f6f8fb 0%, #eef3f7 52%, #fff8f2 100%);
            color: var(--ink);
        }

        .block-container {
            padding-top: 2rem;
            padding-bottom: 2rem;
            max-width: 1180px;
        }

        [data-testid="stHeader"] {
            background: transparent;
        }

        .app-shell {
            border: 1px solid var(--line);
            background: rgba(255, 255, 255, 0.72);
            backdrop-filter: blur(14px);
            border-radius: 18px;
            padding: 1.4rem;
            box-shadow: 0 24px 70px rgba(28, 45, 60, 0.12);
        }

        .hero {
            display: flex;
            justify-content: space-between;
            gap: 1.5rem;
            align-items: flex-end;
            padding: 1.4rem 1.2rem 1.8rem;
            border-bottom: 1px solid var(--line);
        }

        .eyebrow {
            color: var(--green);
            font-size: 0.78rem;
            font-weight: 800;
            letter-spacing: 0.12em;
            text-transform: uppercase;
            margin-bottom: 0.5rem;
        }

        .hero h1 {
            color: var(--ink);
            font-size: clamp(2rem, 4vw, 4rem);
            line-height: 1;
            letter-spacing: 0;
            margin: 0;
        }

        .hero p {
            color: var(--muted);
            max-width: 620px;
            margin: 0.8rem 0 0;
            font-size: 1.05rem;
        }

        .status-pill {
            border: 1px solid rgba(15, 159, 122, 0.25);
            background: rgba(15, 159, 122, 0.1);
            color: #087258;
            border-radius: 999px;
            padding: 0.55rem 0.85rem;
            font-size: 0.88rem;
            font-weight: 700;
            white-space: nowrap;
        }

        .section-title {
            color: var(--ink);
            font-size: 1rem;
            font-weight: 800;
            margin: 0.2rem 0 0.8rem;
        }

        .metric-tile {
            min-height: 92px;
            border: 1px solid var(--line);
            background: var(--panel);
            border-radius: 14px;
            padding: 1rem;
        }

        .metric-label {
            color: var(--muted);
            font-size: 0.78rem;
            font-weight: 700;
            text-transform: uppercase;
        }

        .metric-value {
            color: var(--ink);
            font-size: 1.45rem;
            font-weight: 850;
            margin-top: 0.15rem;
        }

        .result-card {
            border: 1px solid rgba(36, 107, 254, 0.22);
            background:
                linear-gradient(145deg, rgba(36, 107, 254, 0.12), rgba(15, 159, 122, 0.08)),
                rgba(255, 255, 255, 0.9);
            border-radius: 16px;
            padding: 1.3rem;
            min-height: 178px;
        }

        .price-label {
            color: var(--muted);
            font-size: 0.82rem;
            font-weight: 800;
            text-transform: uppercase;
        }

        .price-value {
            color: var(--blue);
            font-size: clamp(2rem, 4vw, 3.5rem);
            font-weight: 900;
            line-height: 1;
            margin-top: 0.4rem;
        }

        .price-note {
            color: var(--muted);
            margin-top: 0.75rem;
        }

        div[data-testid="stForm"] {
            border: 1px solid var(--line);
            background: rgba(255, 255, 255, 0.84);
            border-radius: 16px;
            padding: 1.2rem;
            box-shadow: 0 14px 36px rgba(28, 45, 60, 0.08);
        }

        div[data-testid="stNumberInput"] input,
        div[data-baseweb="select"] {
            border-radius: 10px;
        }

        div.stButton > button {
            width: 100%;
            min-height: 3rem;
            border: 0;
            border-radius: 12px;
            background: linear-gradient(90deg, var(--blue), var(--green));
            color: white;
            font-weight: 800;
            box-shadow: 0 14px 30px rgba(36, 107, 254, 0.24);
        }

        div.stButton > button:hover {
            border: 0;
            color: white;
            transform: translateY(-1px);
        }

        @media (max-width: 760px) {
            .app-shell {
                border-radius: 12px;
                padding: 0.6rem;
            }

            .hero {
                display: block;
                padding: 1rem 0.6rem 1.2rem;
            }

            .status-pill {
                display: inline-block;
                margin-top: 1rem;
            }
        }
    </style>
    """,
    unsafe_allow_html=True,
)

st.markdown('<div class="app-shell">', unsafe_allow_html=True)
st.markdown(
    """
    <div class="hero">
        <div>
            <div class="eyebrow">Machine learning estimate</div>
            <h1>House Price Predictor</h1>
            <p>Adjust the property profile and get an instant model-backed price estimate.</p>
        </div>
        <div class="status-pill">Model ready</div>
    </div>
    """,
    unsafe_allow_html=True,
)

st.write("")

with st.form("prediction_form"):
    left, right = st.columns([1.25, 0.95], gap="large")

    with left:
        st.markdown('<div class="section-title">Property Details</div>', unsafe_allow_html=True)
        area_sqft = st.slider("Area (sq ft)", min_value=300, max_value=10000, value=1600, step=50)

        size_cols = st.columns(3)
        bedrooms = size_cols[0].number_input("Bedrooms", min_value=1, max_value=10, value=3, step=1)
        bathrooms = size_cols[1].number_input("Bathrooms", min_value=1, max_value=10, value=2, step=1)
        stories = size_cols[2].number_input("Stories", min_value=1, max_value=5, value=2, step=1)

        utility_cols = st.columns(2)
        parking = utility_cols[0].number_input(
            "Parking spaces",
            min_value=0,
            max_value=6,
            value=1,
            step=1,
        )
        age_years = utility_cols[1].slider(
            "Property age (years)",
            min_value=0,
            max_value=100,
            value=8,
            step=1,
        )

    with right:
        st.markdown('<div class="section-title">Market Profile</div>', unsafe_allow_html=True)
        location = st.segmented_control(
            "Location",
            ["Rural", "Suburban", "Urban"],
            default="Suburban",
        )
        condition = st.select_slider(
            "Condition",
            options=["Poor", "Fair", "Good", "Excellent"],
            value="Good",
        )

        st.write("")
        summary_cols = st.columns(2)
        summary_cols[0].markdown(
            f"""
            <div class="metric-tile">
                <div class="metric-label">Size</div>
                <div class="metric-value">{area_sqft:,} sq ft</div>
            </div>
            """,
            unsafe_allow_html=True,
        )
        summary_cols[1].markdown(
            f"""
            <div class="metric-tile">
                <div class="metric-label">Rooms</div>
                <div class="metric-value">{bedrooms} / {bathrooms}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    submitted = st.form_submit_button("Calculate Estimate")

if submitted:
    house_features = {
        "area_sqft": area_sqft,
        "bedrooms": bedrooms,
        "bathrooms": bathrooms,
        "stories": stories,
        "parking": parking,
        "age_years": age_years,
        "location": location,
        "condition": condition,
    }

    try:
        price = predict_price(house_features, MODEL_PATH)
        price_per_sqft = price / area_sqft
        st.markdown(
            f"""
            <div class="result-card">
                <div class="price-label">Estimated market price</div>
                <div class="price-value">${price:,.0f}</div>
                <div class="price-note">
                    Approx. ${price_per_sqft:,.0f} per sq ft for a {condition.lower()}
                    {location.lower()} property.
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )
    except FileNotFoundError as error:
        st.error(str(error))
        st.info("Train the model with `python -m src.train`, then run the app again.")

st.markdown("</div>", unsafe_allow_html=True)
