import streamlit as st

st.set_page_config(
    page_title="Contact Us",
    page_icon="📞",
    layout="wide"
)

# ==========================
# THEME
# ==========================

st.markdown("""
<style>

.stApp{
    background:#F8F7F5;
}

.block-container{
    max-width:1150px;
    padding-top:3rem;
}

.contact-label{
    color:#FF6B6B;
    font-size:14px;
    font-weight:700;
    letter-spacing:2px;
    margin-bottom:10px;
}

.contact-title{
    font-size:64px;
    font-weight:800;
    color:#1B1B3A;
    line-height:1;
    margin-bottom:35px;
}

.contact-highlight{
    color:#FF6B6B;
}

.contact-card{
    background:linear-gradient(135deg,#171B45,#143E73);
    border-radius:30px;
    padding:35px;
    color:white;
}

.contact-item{
    background:rgba(255,255,255,0.08);
    padding:14px;
    border-radius:14px;
    margin-bottom:14px;
}

.whatsapp{
    background:#2ECC71;
    color:white;
    text-align:center;
    padding:14px;
    border-radius:30px;
    font-weight:700;
    margin-top:25px;
}

[data-testid="stVerticalBlockBorderWrapper"]{
    background:white !important;
    border-radius:30px !important;
    border:none !important;
    box-shadow:0 4px 12px rgba(0,0,0,0.05) !important;
}

.stTextInput input{
    border-radius:12px;
}

.stTextArea textarea{
    border-radius:12px;
}

.stButton > button{
    width:100%;
    background:linear-gradient(90deg,#FF6B6B,#FF9A1F);
    color:white;
    border:none;
    border-radius:30px;
    height:50px;
    font-weight:700;
}

</style>
""", unsafe_allow_html=True)

# ==========================
# HEADER
# ==========================

st.markdown("""
<div class="contact-label">
GET IN TOUCH
</div>
""", unsafe_allow_html=True)

st.markdown("""
<div class="contact-title">
Contact <span class="contact-highlight">Us</span>
</div>
""", unsafe_allow_html=True)

# ==========================
# MAIN SECTION
# ==========================

left_col, right_col = st.columns([1,1])

# LEFT SIDE

with left_col:

    st.markdown("""
    <div style="
        background:linear-gradient(135deg,#171B45,#143E73);
        border-radius:30px;
        padding:35px;
        color:white;
    ">

    <h2 style="color:white;margin-top:0;">
    Navnirmiti Eduquality
    </h2>

    <div style="
        background:rgba(255,255,255,0.12);
        padding:14px;
        border-radius:14px;
        margin-bottom:14px;
    ">
    📍 Hyderabad, Telangana, India
    </div>

    <div style="
        background:rgba(255,255,255,0.12);
        padding:14px;
        border-radius:14px;
        margin-bottom:14px;
    ">
    📞 +91 98765 43210
    </div>

    <div style="
        background:rgba(255,255,255,0.12);
        padding:14px;
        border-radius:14px;
        margin-bottom:14px;
    ">
    ✉️ hello@edukitconnect.in
    </div>

    <div style="
        background:rgba(255,255,255,0.12);
        padding:14px;
        border-radius:14px;
        margin-bottom:14px;
    ">
    🕒 Mon–Sat, 9am–6pm IST
    </div>

    <div style="
        background:#2ECC71;
        padding:14px;
        border-radius:30px;
        text-align:center;
        font-weight:700;
        margin-top:20px;
    ">
    💬 Order via WhatsApp
    </div>

    <div style="
        text-align:center;
        font-size:28px;
        margin-top:25px;
    ">
    📘 &nbsp;&nbsp; 📸 &nbsp;&nbsp; 🐦 &nbsp;&nbsp; ▶️
    </div>

    </div>
    """, unsafe_allow_html=True)

# RIGHT SIDE

with right_col:

    with st.container(border=True):

        st.markdown("""
        <h1 style="
        color:#1B1B3A;
        font-size:32px;
        font-weight:800;
        ">
        Send us a message
        </h1>
        """, unsafe_allow_html=True)

        name = st.text_input(
            "Name",
            placeholder="Your name"
        )

        email = st.text_input(
            "Email",
            placeholder="your@email.com"
        )

        message = st.text_area(
            "Message",
            height=140,
            placeholder="How can we help you?"
        )

        send = st.button(
            "🚀 Send Message"
        )

        if send:

            if (
                name.strip()
                and email.strip()
                and message.strip()
            ):

                st.success(
                    "✅ Message sent successfully!"
                )

            else:

                st.warning(
                    "Please complete all fields."
                )

# ==========================
# FOOTER
# ==========================

st.write("")
st.write("")

st.markdown("""
<center style="
color:#6B7A99;
padding:20px;
">
© EduKit Connect • Learn. Build. Discover.
</center>
""", unsafe_allow_html=True)