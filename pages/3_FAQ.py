import streamlit as st
import pandas as pd
from pathlib import Path
from utils.chatbot import get_chatbot_response

st.set_page_config(
    page_title="Help Center",
    page_icon="🧩",
    layout="wide"
)

# ==================================
# THEME
# ==================================

st.markdown("""
<style>

.stApp{
    background:#F8F7F5;
}

h1,h2,h3{
    color:#1E1B4B !important;
}

p,label,div{
    color:#64748B;
}

/* Buttons */
.stButton > button{
    background:white;
    border:1px solid #E5E7EB;
    border-radius:20px;
    color:#1E1B4B;
    font-weight:600;
    min-height:45px;
}

.stButton > button:hover{
    border-color:#FF6B6B;
    color:#FF6B6B;
}

/* FAQ Cards */
.streamlit-expanderHeader{
    font-weight:600;
    color:#1E1B4B !important;
}

[data-testid="stExpander"]{
    background:white;
    border:none !important;
    border-radius:18px;
    margin-bottom:15px;
    box-shadow:0 4px 15px rgba(0,0,0,0.05);
}

[data-testid="stTextInput"] input{
    border-radius:12px;
}

</style>
""", unsafe_allow_html=True)

# ==================================
# HEADER
# ==================================

st.markdown(
    "<p style='color:#FF6B6B;font-weight:700;letter-spacing:2px;'>GOT QUESTIONS?</p>",
    unsafe_allow_html=True
)

st.markdown(
    """
    <h1 style='font-size:60px;'>
    Frequently Asked
    <span style='color:#FF6B6B;'>
    Questions
    </span>
    </h1>
    """,
    unsafe_allow_html=True
)

st.markdown(
    """
    <p style='font-size:22px;color:#64748B;max-width:800px;'>
    Everything you need to know about our products,
    educational kits, orders and safety.
    </p>
    """,
    unsafe_allow_html=True
)

st.write("")
st.write("")

# ==================================
# LOAD PRODUCTS
# ==================================

BASE_DIR = Path(__file__).resolve().parent.parent
EXCEL_FILE = BASE_DIR / "Edukit connect data.xlsx"

try:
    products_df = pd.read_excel(
        EXCEL_FILE,
        sheet_name="Products",
        engine="openpyxl"
    )
except Exception as e:
    st.error(f"Error loading products data: {e}")
    st.stop()

# ==================================
# QUICK QUESTIONS
# ==================================

st.subheader("🧩 Popular Questions")

col1, col2 = st.columns(2)

with col1:

    if st.button("What age group is suitable?"):
        st.session_state["question"] = (
            "What age group is suitable?"
        )

    if st.button("Show STEM products"):
        st.session_state["question"] = (
            "Recommend STEM products"
        )

    if st.button("Which products are for math learning?"):
        st.session_state["question"] = (
            "Recommend math learning products"
        )

with col2:

    if st.button("What are the safest products?"):
        st.session_state["question"] = (
            "Safe products"
        )

    if st.button("Show puzzle products"):
        st.session_state["question"] = (
            "Puzzle products"
        )

st.write("")

# ==================================
# CHATBOT
# ==================================

st.subheader("🤖 EduKit Assistant")

question = st.text_input(
    "",
    value=st.session_state.get("question", ""),
    placeholder="Example: Recommend STEM toys for ages 8–12"
)

if st.button("Get Answer"):

    if question.strip():

        result = get_chatbot_response(
            question,
            products_df
        )

        st.write("")

        if isinstance(result, dict):

            st.success(
                result.get(
                    "reply",
                    "No response available"
                )
            )

            products = result.get(
                "products",
                []
            )

            if len(products) > 0:

                st.markdown(
                    "### 📦 Recommended Products"
                )

                cols = st.columns(3)

                for i, product in enumerate(products):

                    with cols[i % 3]:

                        with st.container(border=True):

                            name = product.get(
                                "ProductName",
                                "Product"
                            )

                            price = product.get(
                                "SellPrice",
                                "N/A"
                            )

                            category = product.get(
                                "Category",
                                "N/A"
                            )

                            age = product.get(
                                "AgeGroup",
                                "N/A"
                            )

                            st.markdown(
                                f"### {name}"
                            )

                            st.caption(category)

                            st.write(
                                f"**Age Group:** {age}"
                            )

                            st.write(
                                f"**Price:** ₹{price}"
                            )

        else:
            st.info(result)

st.write("")
st.divider()

# ==================================
# FAQ SECTION
# ==================================

st.markdown(
    """
    <h2 style='font-size:42px;'>
    Frequently Asked Questions
    </h2>
    """,
    unsafe_allow_html=True
)

faq = {

    "Is it safe for kids?":
        """
        Yes. All EduKit products are designed for
        educational use and follow recommended
        child safety guidelines.
        """,

    "What age group is this for?":
        """
        Most products are suitable for children
        aged 6–12 years. Check each product page
        for specific recommendations.
        """,

    "How do I place an order?":
        """
        Browse products and contact us through
        the Contact page for purchases and enquiries.
        """,

    "What if the product is damaged?":
        """
        Contact our support team immediately and
        we will assist with replacements.
        """,

    "Do you offer bulk or school discounts?":
        """
        Yes. Schools and educational institutions
        can request special pricing.
        """,

    "How many puzzles can be made with Tangram?":
        """
        The Tangram kit includes over
        216 puzzle combinations.
        """,

    "Are the sticks and connectors reusable?":
        """
        Yes. They are designed for repeated STEM
        building activities.
        """,

    "Can I reuse the solar eclipse glasses?":
        """
        Only if the glasses remain undamaged and
        meet safety certification requirements.
        """
}

for question, answer in faq.items():

    with st.expander(question):

        st.write(answer)

st.write("")
st.write("")

# ==================================
# FOOTER
# ==================================

st.markdown("---")

st.caption(
    "EduKit Connect • Interactive educational products for schools, parents and young learners."
)
