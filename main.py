 
import streamlit as st

st.set_page_config(
    page_title="CorpPortal",
    page_icon="🏢",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ── Global CSS ──────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Playfair+Display:wght@600;700&family=Source+Sans+3:wght@300;400;500;600&display=swap');

:root {
    --navy:    #0D1B2A;
    --slate:   #1E3A5F;
    --gold:    #C9A84C;
    --gold-lt: #E8C97A;
    --offwhite:#F4F1EC;
    --mid:     #6B7D8F;
    --light:   #D9E4EE;
}

html, body, [class*="css"] {
    font-family: 'Source Sans 3', sans-serif;
    background-color: var(--offwhite);
    color: var(--navy);
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background: var(--navy) !important;
    border-right: 3px solid var(--gold);
}
section[data-testid="stSidebar"] * { color: var(--offwhite) !important; }
section[data-testid="stSidebar"] .stRadio label { font-size: 15px; }

/* Headings */
h1, h2, h3 {
    font-family: 'Playfair Display', serif;
    color: var(--navy);
}

/* Divider accent */
.gold-bar {
    width: 60px; height: 4px;
    background: var(--gold);
    border-radius: 2px;
    margin: 8px 0 24px 0;
}

/* Cards */
.card {
    background: white;
    border: 1px solid var(--light);
    border-left: 4px solid var(--gold);
    border-radius: 4px;
    padding: 28px 32px;
    margin-bottom: 20px;
    box-shadow: 0 2px 12px rgba(13,27,42,0.07);
}

/* Buttons */
div.stButton > button {
    background: var(--navy) !important;
    color: var(--gold) !important;
    border: 2px solid var(--gold) !important;
    border-radius: 3px !important;
    font-family: 'Source Sans 3', sans-serif !important;
    font-weight: 600 !important;
    letter-spacing: 0.08em !important;
    padding: 0.5rem 2rem !important;
    transition: background 0.2s, color 0.2s;
}
div.stButton > button:hover {
    background: var(--gold) !important;
    color: var(--navy) !important;
}

/* Inputs */
input, textarea, select {
    border-radius: 3px !important;
    border: 1px solid var(--light) !important;
    font-family: 'Source Sans 3', sans-serif !important;
}
</style>
""", unsafe_allow_html=True)

# ── Sidebar navigation ───────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("""
        <div style='text-align:center; padding: 24px 0 16px;'>
            <div style='font-size:2.4rem;'>🏢</div>
            <div style='font-family:Playfair Display,serif; font-size:1.4rem;
                        color:#C9A84C; font-weight:700; letter-spacing:0.05em;'>
                CorpPortal
            </div>
            <div style='font-size:0.78rem; color:#9AADBE; margin-top:4px;
                        letter-spacing:0.12em; text-transform:uppercase;'>
                Enterprise Suite
            </div>
        </div>
        <hr style='border-color:#1E3A5F; margin-bottom:20px;'>
    """, unsafe_allow_html=True)

    page = st.radio(
        "Navigate",
        ["🏠  Home", "👤  Sign In", "📝  Sign Up", "ℹ️  About Us",
         "📬  Contact", "💬  Feedback"],
        label_visibility="collapsed"
    )

    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown("""
        <div style='font-size:0.72rem; color:#6B7D8F; text-align:center;
                    padding:16px 0; border-top:1px solid #1E3A5F;'>
            © 2026 CorpPortal Inc.<br>All rights reserved.
        </div>
    """, unsafe_allow_html=True)

# ── Route pages ─────────────────────────────────────────────────────────────
if "Home" in page:
    st.markdown("## Welcome to **CorpPortal**")
    st.markdown('<div class="gold-bar"></div>', unsafe_allow_html=True)
    st.markdown("""
    <div class="card">
        <h3 style='margin-top:0'>Your Enterprise Hub</h3>
        <p style='color:#6B7D8F; font-size:1.05rem; line-height:1.7'>
            CorpPortal brings together everything your organisation needs —
            seamless sign-in, team collaboration, and direct feedback channels —
            under one refined, secure platform.
        </p>
    </div>
    """, unsafe_allow_html=True)

    col1, col2, col3 = st.columns(3)
    for col, icon, title, desc in [
        (col1, "🔐", "Secure Access", "Enterprise-grade authentication for your entire team."),
        (col2, "📊", "Insightful Feedback", "Collect and act on structured user feedback."),
        (col3, "🌐", "Always Connected", "Multi-channel contact and support built in."),
    ]:
        with col:
            st.markdown(f"""
            <div class="card" style='text-align:center'>
                <div style='font-size:2rem'>{icon}</div>
                <h3 style='margin:8px 0 6px'>{title}</h3>
                <p style='color:#6B7D8F; font-size:0.93rem'>{desc}</p>
            </div>
            """, unsafe_allow_html=True)

elif "Sign In" in page:
    from pages.Signin import show; show()

elif "Sign Up" in page:
    from pages.Signup import show; show()

elif "About" in page:
    from pages.Aboutus import show; show()

elif "Contact" in page:
    from pages.Contacts import show; show()

elif "Feedback" in page:
    from pages.Feedback import show; show()