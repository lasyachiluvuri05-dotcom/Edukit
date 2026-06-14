import streamlit as st

st.set_page_config(
    page_title="EduKit Connect",
    page_icon="🧩",
    layout="wide"
)

# -------------------------------
# THEME
# -------------------------------

st.markdown("""
<style>

.main {
    background-color:#F8F7F5;
}

.block-container{
    padding-top:2rem;
    padding-bottom:2rem;
    max-width:1200px;
}

h1,h2,h3{
    color:white;
}

[data-testid="stMetricValue"]{
    color:white;
}

.stButton>button{
    border-radius:15px;
    height:55px;
    font-weight:bold;
    font-size:16px;
}

</style>
""", unsafe_allow_html=True)

# -------------------------------
# HERO SECTION
# -------------------------------

st.markdown("""
<div style="
background:linear-gradient(135deg,#16213E,#0F3460);
padding:60px;
border-radius:30px;
margin-bottom:30px;
">

<div style="
display:inline-block;
padding:8px 18px;
border-radius:20px;
border:1px solid rgba(255,255,255,0.2);
background:rgba(255,255,255,0.08);
margin-bottom:20px;
color:white;
">
🟢 Hyderabad's #1 Educational Toy Marketplace
</div>

<h1 style="
font-size:70px;
margin-bottom:0px;
line-height:1.0;
color:white;
">
Learn it.
</h1>

<h1 style="
font-size:70px;
margin-top:0px;
margin-bottom:0px;
line-height:1.0;
color:#FFD700;
">
Build it.
</h1>

<h1 style="
font-size:70px;
margin-top:0px;
line-height:1.0;
color:#1DD3B0;
">
See it.
</h1>

<p style="
font-size:22px;
color:#d1d5db;
max-width:800px;
">
Educational kits for curious minds.
Connecting Hyderabad parents and schools
with hands-on learning products.
</p>

</div>
""", unsafe_allow_html=True)

# -------------------------------
# BUTTONS
# -------------------------------

col1,col2 = st.columns(2)

with col1:
    if st.button(
        "🛒 Explore Products",
        use_container_width=True
    ):
        st.switch_page("pages/1_Shop.py")

with col2:
    if st.button(
        "📖 Usage Guide",
        use_container_width=True
    ):
        st.switch_page("pages/2_Usage_Guide.py")

st.write("")

# -------------------------------
# STATS
# -------------------------------

c1,c2,c3 = st.columns(3)

with c1:
    st.markdown("""
### ⭐ 10+

Products
""")

with c2:
    st.markdown("""
### ⭐ 4.7

Avg Rating
""")

with c3:
    st.markdown("""
### ⭐ ₹15

Starts At
""")

st.divider()

# -------------------------------
# ABOUT NAVNIRMITI
# -------------------------------

st.markdown("## 🎓 About Navnirmiti Eduquality")

col1,col2 = st.columns([1.2,1])

with col1:

    st.write("""
We are a Hyderabad-based educational toy company
with one mission: make learning tangible.

Every kit we produce is designed to get children's
hands moving and minds thinking — no screens required.

From classic puzzles to STEM builders, our products
are trusted by hundreds of Hyderabad families and schools.
""")

with col2:

    st.info("🔒 Safe & Tested")
    st.info("🧠 Curriculum Aligned")
    st.info("💰 Affordable")
    st.info("🤝 Made in India")

st.divider()

# -------------------------------
# FEATURED PRODUCTS
# -------------------------------

st.markdown("## 🌟 Featured Products")

col1,col2,col3 = st.columns(3)

with col1:

    st.markdown("""
### 🧩 Tangram – 216 Puzzles

Build shapes and improve
problem-solving skills.
""")

with col2:

    st.markdown("""
### 🧲 Magnetic Builder Set

Create 3D structures
and STEM projects.
""")

with col3:

    st.markdown("""
### 🔬 Junior Science Kit

Fun experiments for
young scientists.
""")

st.divider()

# -------------------------------
# WHY CHOOSE US
# -------------------------------

st.markdown("## ✨ Why Choose EduKit Connect?")

left,right = st.columns(2)

with left:

    st.success("🎓 Interactive Learning Products")
    st.success("🏆 Trusted Educational Brands")
    st.success("💰 Affordable Pricing")

with right:

    st.success("📖 Step-by-Step Usage Guides")
    st.success("⭐ Customer Reviews")
    st.success("🤖 AI Help Center")

st.divider()

# -------------------------------
# CTA SECTION
# -------------------------------

st.markdown("""
<div style="
background:linear-gradient(90deg,#FF6B6B,#A855F7);
padding:50px;
border-radius:25px;
text-align:center;
margin-top:20px;
margin-bottom:30px;
">

<h1 style="color:white;">
Ready to Start Learning?
</h1>

<p style="
font-size:20px;
color:white;
">
Explore educational products designed
to make learning fun.
</p>

</div>
""", unsafe_allow_html=True)

c1,c2 = st.columns(2)

with c1:
    if st.button(
        "🛒 Browse Products",
        use_container_width=True,
        key="cta_shop"
    ):
        st.switch_page("pages/1_Shop.py")

with c2:
    if st.button(
        "📖 Usage Guide",
        use_container_width=True,
        key="cta_guide"
    ):
        st.switch_page("pages/2_Usage_Guide.py")

st.write("")
st.write("")

# -------------------------------
# FOOTER
# -------------------------------

st.markdown("""
---
### EduKit Connect

Connecting Hyderabad families with
hands-on educational products that make
learning joyful and screen-free.

📍 Hyderabad, Telangana

📧 hello@edukitconnect.in

📞 +91 98765 43210

© 2026 Navnirmiti Eduquality
""")