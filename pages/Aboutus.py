  import streamlit as st

def show():
    st.markdown("## About Us")
    st.markdown('<div class="gold-bar"></div>', unsafe_allow_html=True)

    # Hero card
    st.markdown("""
    <div class="card">
        <h3 style='margin-top:0'>Who We Are</h3>
        <p style='color:#6B7D8F; font-size:1.05rem; line-height:1.8'>
            Founded in 2018, <strong>CorpPortal</strong> is a leading enterprise software company
            dedicated to streamlining internal operations for organisations of all sizes.
            We believe that great tools should be both powerful and effortless to use —
            empowering teams to focus on what truly matters.
        </p>
    </div>
    """, unsafe_allow_html=True)

    # Mission & Vision
    c1, c2 = st.columns(2)
    with c1:
        st.markdown("""
        <div class="card">
            <div style='font-size:1.8rem'>🎯</div>
            <h3 style='margin-top:8px'>Our Mission</h3>
            <p style='color:#6B7D8F; line-height:1.7; font-size:0.97rem'>
                To deliver enterprise-grade software that removes friction, accelerates
                decision-making, and drives measurable outcomes for every client.
            </p>
        </div>
        """, unsafe_allow_html=True)
    with c2:
        st.markdown("""
        <div class="card">
            <div style='font-size:1.8rem'>🔭</div>
            <h3 style='margin-top:8px'>Our Vision</h3>
            <p style='color:#6B7D8F; line-height:1.7; font-size:0.97rem'>
                A world where every organisation — regardless of size — has access to
                the tools that the Fortune 500 have relied on for decades.
            </p>
        </div>
        """, unsafe_allow_html=True)

    # Stats
    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown("### By the Numbers")
    st.markdown('<div class="gold-bar"></div>', unsafe_allow_html=True)

    s1, s2, s3, s4 = st.columns(4)
    for col, num, label in [
        (s1, "500+",  "Enterprise Clients"),
        (s2, "40+",   "Countries Served"),
        (s3, "99.9%", "Uptime SLA"),
        (s4, "2M+",   "Active Users"),
    ]:
        with col:
            st.markdown(f"""
            <div class="card" style='text-align:center; padding:20px'>
                <div style='font-family:Playfair Display,serif; font-size:2rem;
                            color:#C9A84C; font-weight:700'>{num}</div>
                <div style='color:#6B7D8F; font-size:0.88rem; margin-top:4px'>{label}</div>
            </div>
            """, unsafe_allow_html=True)

    # Team
    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown("### Leadership Team")
    st.markdown('<div class="gold-bar"></div>', unsafe_allow_html=True)

    team = [
        ("👨‍💼", "James Harrington", "Chief Executive Officer",
         "20+ years in enterprise software. Former VP at Oracle."),
        ("👩‍💼", "Priya Shankar", "Chief Technology Officer",
         "Ex-Google engineer. Expert in distributed systems."),
        ("👨‍🎨", "Luca Mancini", "Chief Design Officer",
         "Award-winning UX designer with roots in Milan."),
    ]
    cols = st.columns(3)
    for col, (icon, name, title, bio) in zip(cols, team):
        with col:
            st.markdown(f"""
            <div class="card" style='text-align:center'>
                <div style='font-size:2.5rem'>{icon}</div>
                <h3 style='margin:10px 0 2px; font-size:1.05rem'>{name}</h3>
                <div style='color:#C9A84C; font-size:0.82rem; font-weight:600;
                            text-transform:uppercase; letter-spacing:0.08em;
                            margin-bottom:10px'>{title}</div>
                <p style='color:#6B7D8F; font-size:0.9rem; line-height:1.6'>{bio}</p>
            </div>
            """, unsafe_allow_html=True)
