import streamlit as st
import pandas as pd
from data.usage_guide import load_usage_guide
from data.products import load_products

st.set_page_config(
    page_title="Usage Guide",
    page_icon="📖",
    layout="wide"
)

# ===================================
# THEME
# ===================================

st.markdown("""
<style>

/* Main App */
.stApp{
    background-color:#F8F7F5;
}

/* Headings */
h1,h2,h3{
    color:#1E1B4B !important;
    font-weight:700 !important;
}

/* Text */
p,div,label{
    color:#64748B;
}

/* Product Buttons */
.stButton > button{
    background:white;
    color:#1E1B4B;
    border:1px solid #E5E7EB;
    border-radius:25px;
    padding:10px;
    font-weight:600;
    min-height:45px;
}

.stButton > button:hover{
    border-color:#A855F7;
    color:#A855F7;
}

/* Cards */
[data-testid="stVerticalBlockBorderWrapper"]{
    background:white;
    border-radius:22px;
    border:1px solid #ECECEC;
    box-shadow:0 4px 18px rgba(0,0,0,0.05);
}

/* Metrics */
[data-testid="stMetric"]{
    background:white;
    border-radius:12px;
}

/* Sidebar */
[data-testid="stSidebar"]{
    background:#FFFFFF;
}

/* Divider */
hr{
    border-color:#E5E7EB;
}

</style>
""", unsafe_allow_html=True)

# ===================================
# LOAD DATA
# ===================================

guide_df = load_usage_guide()
products_df = load_products()

if guide_df.empty:
    st.error("No Usage Guide data found.")
    st.stop()

if products_df.empty:
    st.error("No Product data found.")
    st.stop()

# ===================================
# FIND COLUMNS
# ===================================

product_col = None

for col in [
    "ProductID",
    "Product ID",
    "product_id",
    "ID",
    "Product"
]:
    if col in guide_df.columns:
        product_col = col
        break

if product_col is None:
    st.error("No Product ID column found.")
    st.stop()

id_col = None
name_col = None

for col in ["ProductID", "Product ID", "ID"]:
    if col in products_df.columns:
        id_col = col
        break

for col in ["ProductName", "Product Name", "Name"]:
    if col in products_df.columns:
        name_col = col
        break

if id_col is None or name_col is None:
    st.error("Product sheet must contain ProductID and ProductName columns.")
    st.stop()

# ===================================
# PRODUCT MAP
# ===================================

product_map = dict(
    zip(
        products_df[name_col],
        products_df[id_col]
    )
)

product_names = sorted(product_map.keys())

# ===================================
# HERO SECTION
# ===================================

st.markdown(
    "<p style='color:#FF6B6B;font-weight:700;letter-spacing:2px;'>STEP-BY-STEP</p>",
    unsafe_allow_html=True
)

st.markdown(
    """
    <h1 style='font-size:60px;margin-top:-15px;'>
    Usage <span style='color:#FF6B6B;'>Guide</span>
    </h1>
    """,
    unsafe_allow_html=True
)

st.markdown(
    """
    <p style='font-size:24px;color:#64748B;max-width:800px;'>
    Learn how to get the most from every EduKit product —
    with safety tips and fun learning activities included.
    </p>
    """,
    unsafe_allow_html=True
)

st.write("")

# ===================================
# PRODUCT SELECTOR
# ===================================

if "selected_product" not in st.session_state:
    st.session_state.selected_product = product_names[0]

rows = [
    product_names[i:i+4]
    for i in range(0, len(product_names), 4)
]

for row in rows:

    cols = st.columns(len(row))

    for i, product in enumerate(row):

        with cols[i]:

            if st.button(
                product,
                key=f"btn_{product}",
                use_container_width=True
            ):
                st.session_state.selected_product = product

st.write("")
st.write("")

selected_name = st.session_state.selected_product
selected_product_id = product_map[selected_name]

# ===================================
# FILTER GUIDE
# ===================================

filtered_df = guide_df[
    guide_df[product_col] == selected_product_id
]

if "StepNumber" in filtered_df.columns:
    filtered_df = filtered_df.sort_values("StepNumber")

# ===================================
# SECTION TITLE
# ===================================

st.markdown(
    f"""
    <h2 style='font-size:42px;color:#1E1B4B;'>
    Instructions for {selected_name}
    </h2>
    """,
    unsafe_allow_html=True
)

st.write("")

# ===================================
# STEP CARDS
# ===================================

cols = st.columns(3)

for i, (_, row) in enumerate(filtered_df.iterrows()):

    step_num = row.get("StepNumber", i + 1)

    instruction = row.get(
        "StepInstruction",
        "No instruction available"
    )

    safety_note = row.get(
        "SafetyNote",
        ""
    )

    with cols[i % 3]:

        with st.container(border=True):

            st.markdown(
                f"""
                <div style="
                width:50px;
                height:50px;
                border-radius:50%;
                background:linear-gradient(
                    135deg,
                    #A855F7,
                    #EC4899
                );
                color:white;
                font-weight:bold;
                display:flex;
                align-items:center;
                justify-content:center;
                font-size:22px;
                margin-bottom:15px;
                ">
                {step_num}
                </div>
                """,
                unsafe_allow_html=True
            )

            st.markdown(
                f"""
                <div style="
                color:#1E1B4B;
                font-size:20px;
                font-weight:600;
                min-height:90px;
                ">
                {instruction}
                </div>
                """,
                unsafe_allow_html=True
            )

            if (
                pd.notna(safety_note)
                and str(safety_note).strip()
            ):
                st.warning(
                    f"⚠️ {safety_note}"
                )

st.write("")
st.divider()

# ===================================
# LEARNING TIPS
# ===================================

st.markdown(
    """
    <h2 style='color:#1E1B4B;'>
    💡 Learning Tips
    </h2>
    """,
    unsafe_allow_html=True
)

tip1, tip2, tip3 = st.columns(3)

with tip1:
    st.success(
        """
        **Practice Regularly**

        Repeating activities helps improve learning outcomes.
        """
    )

with tip2:
    st.success(
        """
        **Learn Together**

        Parents and teachers can make activities more engaging.
        """
    )

with tip3:
    st.success(
        """
        **Explore Creativity**

        Encourage children to experiment beyond instructions.
        """
    )

st.write("")
st.write("")

# ===================================
# FOOTER
# ===================================

st.markdown("---")

st.caption(
    "EduKit Connect • Interactive educational products for schools, parents and young learners."
)