import streamlit as st

st.set_page_config(
    page_title="About EduKit Connect",
    page_icon="🏫",
    layout="wide"
)

# =====================================
# THEME
# =====================================

st.markdown("""
<style>

.stApp{
    background:#F8F7F5;
}

.main{
    background:#F8F5F0;
}

.block-container{
    max-width:1200px;
    padding-top:2rem;
}

.hero-card{
    background:linear-gradient(135deg,#171B45,#143E73);
    border-radius:35px;
    padding:60px;
    color:white;
    margin-bottom:40px;
}

.story-label{
    color:#00E5C3;
    font-size:14px;
    font-weight:700;
    letter-spacing:2px;
    margin-bottom:20px;
}

.hero-title{
    font-size:58px;
    font-weight:800;
    margin-bottom:20px;
}

.hero-text{
    font-size:20px;
    line-height:1.8;
    max-width:700px;
    color:#E8EDF8;
}

.section-title{
    color:#1B1B3A;
    font-size:38px;
    font-weight:800;
}

.card-title{
    color:#1B1B3A;
    font-size:28px;
    font-weight:700;
}

.card-text{
    color:#6B7A99;
    font-size:18px;
    line-height:1.8;
}

[data-testid="stVerticalBlockBorderWrapper"]{
    background:white !important;
    border-radius:28px !important;
    border:none !important;
    box-shadow:0 4px 12px rgba(0,0,0,0.05) !important;
}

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

</style>
""", unsafe_allow_html=True)

# =====================================
# HERO SECTION
# =====================================

st.markdown("""
<div class="hero-card">

<div class="story-label">
OUR STORY
</div>

<div class="hero-title">
Navnirmiti Eduquality
</div>

<div class="hero-text">
We started with a simple belief: children learn best when they can touch,
build and explore.

From a small workshop in Hyderabad, we now reach hundreds of families
and schools with hands-on educational kits that encourage creativity,
problem-solving and joyful learning.
</div>

</div>
""", unsafe_allow_html=True)

# =====================================
# MISSION & VISION
# =====================================

col1, col2 = st.columns(2)

with col1:
    with st.container(border=True):

        st.markdown("## 🎯")

        st.markdown("""
<div class="card-title">
Our Mission
</div>
""", unsafe_allow_html=True)

        st.markdown("""
<div class="card-text">
To make quality educational tools accessible to every child in Hyderabad,
bridging the gap between rote learning and true understanding through
play-based education.
</div>
""", unsafe_allow_html=True)

with col2:
    with st.container(border=True):

        st.markdown("## 👁️")

        st.markdown("""
<div class="card-title">
Our Vision
</div>
""", unsafe_allow_html=True)

        st.markdown("""
<div class="card-text">
A Hyderabad where every child has access to screen-free learning tools
that develop creativity, critical thinking and a love for discovery.
</div>
""", unsafe_allow_html=True)

st.write("")
st.write("")

# =====================================
# PRODUCER / SCHOOL CONNECT
# =====================================

with st.container(border=True):

    st.markdown("""
<div class="section-title">
Producer / School Connect
</div>
""", unsafe_allow_html=True)

    st.markdown("""
<div class="card-text">
Are you a school or bulk buyer?
Reach out for special pricing and partnerships.
</div>
""", unsafe_allow_html=True)

    st.write("")

    col1, col2 = st.columns(2)

    with col1:
        name = st.text_input(
            "Name",
            placeholder="Your full name"
        )

    with col2:
        organisation = st.text_input(
            "Organisation",
            placeholder="School or company name"
        )

    col3, col4 = st.columns(2)

    with col3:
        email = st.text_input(
            "Email",
            placeholder="your@email.com"
        )

    with col4:
        phone = st.text_input(
            "Phone",
            placeholder="+91 98765 43210"
        )

    message = st.text_area(
        "Message",
        placeholder="Tell us about your bulk requirement or partnership idea..."
    )

    send = st.button(
    "Send Message →",
    use_container_width=True
)

if send:

    if (
        name.strip()
        and organisation.strip()
        and email.strip()
        and phone.strip()
        and message.strip()
    ):

        st.success(
            "✅ Message sent successfully! We will contact you soon."
        )

        st.balloons()

    else:

        st.warning(
            "⚠️ Please fill in all fields."
        )

st.write("")
st.write("")

# =====================================
# WHY EDUKIT
# =====================================

st.markdown("""
<div class="section-title">
🚀 Why EduKit Connect?
</div>
""", unsafe_allow_html=True)

col1, col2, col3 = st.columns(3)

with col1:
    with st.container(border=True):
        st.markdown("### 🧩")
        st.markdown("### Hands-On Learning")
        st.write(
            "Interactive educational products designed to improve creativity and problem-solving."
        )

with col2:
    with st.container(border=True):
        st.markdown("### 🏫")
        st.markdown("### School Friendly")
        st.write(
            "Perfect for classrooms, activity centers, STEM labs and educational programs."
        )

with col3:
    with st.container(border=True):
        st.markdown("### ⭐")
        st.markdown("### Trusted Products")
        st.write(
            "Curated educational tools from Navnirmiti Eduquality with proven learning value."
        )

st.write("")
st.write("")

st.markdown(
    "<center style='color:#6B7A99;'>© EduKit Connect • Learn. Build. Discover.</center>",
    unsafe_allow_html=True
)