import streamlit as st
import pandas as pd
from pathlib import Path
from datetime import datetime

# ==========================================
# PAGE CONFIG
# ==========================================

st.set_page_config(
    page_title="Customer Reviews",
    page_icon="⭐",
    layout="wide"
)

# ==========================================
# THEME
# ==========================================

st.markdown("""
<style>

/* PAGE BACKGROUND */

.stApp{
    background:#F8F7F5;
}

.main{
    background:#F8F5F0;
}

[data-testid="stSidebar"]{
    background:white;
}

/* MAIN CONTAINER */

.block-container{
    padding-top:3rem;
    max-width:1200px;
}

/* HERO */

.review-title{
    font-size:64px;
    font-weight:800;
    color:#1B1B3A;
    line-height:1;
}

.review-highlight{
    color:#FF6B6B;
}

.review-subtitle{
    color:#6B7A99;
    font-size:22px;
    margin-bottom:35px;
}

.small-heading{
    color:#FF6B6B;
    font-weight:700;
    letter-spacing:2px;
    font-size:14px;
}

/* CARDS */

[data-testid="stVerticalBlockBorderWrapper"]{
    background:white;
    border-radius:24px;
    border:1px solid #EFE8E0;
    box-shadow:0 4px 12px rgba(0,0,0,0.04);
}

/* INPUTS */

.stTextInput input{
    border-radius:12px;
}

.stTextArea textarea{
    border-radius:12px;
}

.stSelectbox div[data-baseweb="select"]{
    border-radius:12px;
}

/* BUTTON */

.stButton > button{
    background:#FF6B6B;
    color:white;
    border:none;
    border-radius:14px;
    font-weight:700;
    height:48px;
}

.stButton > button:hover{
    background:#F255A6;
    color:white;
}

/* SLIDER */

.stSlider [data-baseweb="slider"] div{
    color:#FF6B6B;
}

</style>
""", unsafe_allow_html=True)

# ==========================================
# LOAD DATA
# ==========================================

BASE_DIR = Path(__file__).resolve().parent.parent
EXCEL_FILE = BASE_DIR / "Edukit connect data.xlsx"

try:

    reviews_df = pd.read_excel(
        EXCEL_FILE,
        sheet_name="Reviews",
        engine="openpyxl"
    )

    products_df = pd.read_excel(
        EXCEL_FILE,
        sheet_name="Products",
        engine="openpyxl"
    )

except Exception as e:

    st.error(f"Error loading data: {e}")
    st.stop()

# ==========================================
# MERGE PRODUCT NAMES
# ==========================================

reviews_df = reviews_df.merge(
    products_df[
        ["ProductID", "ProductName"]
    ],
    on="ProductID",
    how="left"
)

# ==========================================
# HERO SECTION
# ==========================================

st.markdown(
    """
    <div class='small-heading'>
    WHAT PARENTS SAY
    </div>
    """,
    unsafe_allow_html=True
)

st.markdown(
    """
    <div class='review-title'>
    Customer <span class='review-highlight'>Reviews</span>
    </div>
    """,
    unsafe_allow_html=True
)

st.markdown(
    """
    <div class='review-subtitle'>
    Real reviews from Hyderabad families who use our products every day.
    </div>
    """,
    unsafe_allow_html=True
)

# ==========================================
# PRODUCT RATINGS
# ==========================================

st.subheader("⭐ Product Ratings")

product_stats = (
    reviews_df
    .groupby("ProductName")
    .agg(
        AvgRating=("Rating", "mean"),
        Count=("Rating", "count")
    )
    .reset_index()
)

for start in range(0, len(product_stats), 4):

    cols = st.columns(4)

    for idx, row in enumerate(
        product_stats.iloc[start:start+4].itertuples()
    ):

        with cols[idx]:

            with st.container(border=True):

                st.markdown("### ⭐")

                st.markdown(
                    f"**{row.ProductName}**"
                )

                st.markdown(
                    "⭐" * round(row.AvgRating)
                )

                st.metric(
                    "Average Rating",
                    f"{row.AvgRating:.1f}/5"
                )

                st.caption(
                    f"{row.Count} review(s)"
                )

st.write("")
st.divider()

# ==========================================
# CUSTOMER REVIEWS
# ==========================================

st.subheader("💬 Customer Reviews")

cols = st.columns(3)

for i, (_, review) in enumerate(reviews_df.iterrows()):

    with cols[i % 3]:

        with st.container(border=True):

            reviewer = str(
                review["ReviewerName"]
            )

            product = str(
                review["ProductName"]
            )

            rating = int(
                review["Rating"]
            )

            review_text = str(
                review["ReviewText"]
            )

            initial = reviewer[0].upper()

            avatar_col, info_col = st.columns([1, 4])

            with avatar_col:

                st.markdown(
                    f"""
                    <div style="
                        width:55px;
                        height:55px;
                        border-radius:50%;
                        background:linear-gradient(
                            135deg,
                            #B14BF4,
                            #F255A6
                        );
                        display:flex;
                        align-items:center;
                        justify-content:center;
                        color:white;
                        font-weight:700;
                        font-size:22px;
                        text-align:center;
                        margin-top:5px;
                    ">
                    {initial}
                    </div>
                    """,
                    unsafe_allow_html=True
                )

            with info_col:

                st.markdown(
                    f"**{reviewer}**"
                )

                st.caption(product)

            st.markdown(
                "⭐" * rating
            )

            st.write(
                review_text
            )

            if (
                "Date" in reviews_df.columns
                and pd.notna(review["Date"])
            ):

                date_text = pd.to_datetime(
                    review["Date"]
                ).strftime("%b %d, %Y")

                st.caption(
                    f"Reviewed on {date_text}"
                )

st.write("")
st.divider()

# ==========================================
# WRITE REVIEW
# ==========================================

st.markdown(
    """
    <h2 style="
        color:#1B1B3A;
        font-size:42px;
        font-weight:800;
    ">
    ✍️ Write a Review
    </h2>
    """,
    unsafe_allow_html=True
)

st.caption(
    "Share your experience with other parents."
)

product_names = sorted(
    products_df["ProductName"]
    .dropna()
    .unique()
    .tolist()
)

selected_review_product = st.selectbox(
    "Select Product",
    product_names
)

name = st.text_input(
    "Your Name"
)

rating = st.slider(
    "Rating",
    1,
    5,
    5
)

review_text = st.text_area(
    "Your Review"
)

submit = st.button(
    "🚀 Submit Review",
    use_container_width=True
)

# ==========================================
# SAVE REVIEW
# ==========================================

if submit:

    if name.strip() and review_text.strip():

        product_id = products_df[
            products_df["ProductName"]
            == selected_review_product
        ]["ProductID"].iloc[0]

        new_review = pd.DataFrame([
            {
                "ReviewID":
                len(reviews_df) + 1,

                "ProductID":
                product_id,

                "ReviewerName":
                name,

                "Rating":
                rating,

                "ReviewText":
                review_text,

                "Date":
                datetime.now().strftime(
                    "%Y-%m-%d"
                )
            }
        ])

        updated_reviews = pd.concat(
            [
                reviews_df.drop(
                    columns=["ProductName"]
                ),
                new_review
            ],
            ignore_index=True
        )

        with pd.ExcelWriter(
            EXCEL_FILE,
            engine="openpyxl",
            mode="a",
            if_sheet_exists="replace"
        ) as writer:

            updated_reviews.to_excel(
                writer,
                sheet_name="Reviews",
                index=False
            )

        st.success(
            "⭐ Review submitted successfully!"
        )

        st.rerun()

    else:

        st.warning(
            "Please enter your name and review."
        )