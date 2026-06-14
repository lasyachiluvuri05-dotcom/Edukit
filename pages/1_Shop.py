import streamlit as st
from data.products import load_products

# ==================================
# PAGE CONFIG
# ==================================

st.set_page_config(
    page_title="Our Products",
    page_icon="🛒",
    layout="wide"
)

# ==================================
# PAGE THEME
# ==================================

st.markdown("""
<style>

.stApp{
    background:#F8F5F0;
}

.main{
    background:#F8F7F5;
}

.block-container{
    max-width:1200px;
    padding-top:5rem;
    padding-bottom:3rem;
}

h1,h2,h3{
    color:#1B1B3A;
}

.stTextInput input,
.stSelectbox div[data-baseweb="select"]{
    border-radius:16px !important;
}

.stButton > button{
    border-radius:14px;
    font-weight:700;
    border:1px solid #E5E5E5;
}

.stButton > button:hover{
    border-color:#FF6B6B;
}

div[data-testid="metric-container"]{
    background:white;
    border:1px solid #EFE8E0;
    border-radius:16px;
    padding:12px;
}

[data-testid="stVerticalBlockBorderWrapper"]{
    background:white !important;
    border:none !important;
    border-radius:24px !important;
    box-shadow:
        0 10px 30px rgba(0,0,0,0.08),
        0 3px 10px rgba(0,0,0,0.04) !important;
    padding:22px !important;
    margin-bottom:25px !important;
}

</style>
""", unsafe_allow_html=True)

# ==================================
# LOAD DATA
# ==================================

df = load_products()

if df.empty:
    st.error("No products found.")
    st.stop()

# ==================================
# HEADER
# ==================================

st.markdown("""
<div style="
color:#FF6B6B;
font-size:14px;
font-weight:800;
letter-spacing:3px;
margin-bottom:20px;
text-transform:uppercase;
">
ALL PRODUCTS
</div>
""", unsafe_allow_html=True
)

st.markdown("""
<h1 style="
font-size:90px;
font-weight:900;
line-height:1;
margin-bottom:25px;
font-family:inherit;
">
<span style="color:#1B1B3A;">Our</span>
<span style="color:#FF6B6B;"> Products</span>
</h1>
""", unsafe_allow_html=True
)

st.markdown("""
<div style="
font-size:22px;
line-height:1.8;
color:#65748B;
margin-bottom:35px;
max-width:900px;
">
Explore educational toys, STEM kits, puzzles, science tools and learning games designed to make learning fun and interactive.
</div>
""", unsafe_allow_html=True)

# ==================================
# FILTERS
# ==================================

col1, col2, col3 = st.columns([2,1,1])

with col1:
    search = st.text_input(
        "🔍 Search Products",
        placeholder="Search products..."
    )

with col2:

    categories = ["All"] + sorted(
        df["Category"]
        .dropna()
        .unique()
        .tolist()
    )

    selected_category = st.selectbox(
        "Category",
        categories
    )

with col3:

    age_groups = ["All"] + sorted(
        df["AgeGroup"]
        .astype(str)
        .dropna()
        .unique()
        .tolist()
    )

    selected_age = st.selectbox(
        "Age Group",
        age_groups
    )

# ==================================
# APPLY FILTERS
# ==================================

filtered_df = df.copy()

if search:
    filtered_df = filtered_df[
        filtered_df["ProductName"]
        .astype(str)
        .str.contains(
            search,
            case=False,
            na=False
        )
    ]

if selected_category != "All":
    filtered_df = filtered_df[
        filtered_df["Category"] == selected_category
    ]

if selected_age != "All":
    filtered_df = filtered_df[
        filtered_df["AgeGroup"]
        .astype(str) == selected_age
    ]

st.markdown(
    f"""
    <div style="
        background:#EAF7EC;
        color:#2E7D32;
        padding:16px;
        border-radius:14px;
        font-weight:600;
        margin-bottom:20px;
    ">
    {len(filtered_df)} products found
    </div>
    """,
    unsafe_allow_html=True
)

st.write("")

# ==================================
# PRODUCT GRID
# ==================================

cols = st.columns(3)

for i, (_, row) in enumerate(filtered_df.iterrows()):

    with cols[i % 3]:

        with st.container(border=True):

            product_name = row.get("ProductName", "")
            category = row.get("Category", "")
            short_desc = row.get("ShortDesc", "")
            full_desc = row.get("FullDescription", "")
            brand = row.get("BrandName", "")
            size = row.get("ProductSize", "")
            age = row.get("AgeGroup", "")
            stock = row.get("StockStatus", "")
            price = row.get("SellPrice", "")
            mrp = row.get("MRP", "")
            discount = row.get("Discount", "")

            st.markdown("""
            <div style='font-size:42px; margin-bottom:10px;'>
            🧩
            </div>
            """, unsafe_allow_html=True)

            st.subheader(product_name)

            if str(stock).lower() == "in stock":
                st.caption("🟢 In Stock")
            else:
                st.caption("🔴 Out of Stock")

            st.write(short_desc)

            p1, p2 = st.columns(2)

            with p1:
                st.metric(
                    "Price",
                    f"₹{price}"
                )

            with p2:
                st.metric(
                    "MRP",
                    f"₹{mrp}"
                )

            toggle_key = f"show_{i}"

            if toggle_key not in st.session_state:
                st.session_state[toggle_key] = False

            if st.button(
                (
                    "View Details"
                    if not st.session_state[toggle_key]
                    else "Hide Details"
                ),
                key=f"btn_{i}",
                use_container_width=True
            ):
                st.session_state[toggle_key] = (
                    not st.session_state[toggle_key]
                )

            if st.session_state[toggle_key]:

                if str(discount).strip():
                    st.info(
                        f"🎉 Discount: {discount}"
                    )

                st.write("**Category:**", category)
                st.write("**Age Group:**", age)
                st.write("**Brand:**", brand)
                st.write("**Size:**", size)

                st.write("### Description")
                st.write(full_desc)

                st.write(
                    f"**Selling Price:** ₹{price}"
                )

                st.write(
                    f"**MRP:** ₹{mrp}"
                )

            st.divider()