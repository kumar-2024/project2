 
import streamlit as st

def show():
    st.markdown("## Feedback")
    st.markdown('<div class="gold-bar"></div>', unsafe_allow_html=True)

    col, _ = st.columns([1.6, 1])
    with col:
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.markdown("#### Share Your Experience")
        st.markdown("<p style='color:#6B7D8F; margin-top:-8px; margin-bottom:24px;'>"
                    "Your feedback shapes the future of CorpPortal.</p>",
                    unsafe_allow_html=True)

        name  = st.text_input("Your Name", placeholder="Optional")
        email = st.text_input("Email (optional)", placeholder="for follow-up")

        st.markdown("**Overall Satisfaction**")
        rating = st.radio(
            "Overall Satisfaction",
            ["⭐ Poor", "⭐⭐ Fair", "⭐⭐⭐ Good",
             "⭐⭐⭐⭐ Very Good", "⭐⭐⭐⭐⭐ Excellent"],
            horizontal=True,
            label_visibility="collapsed"
        )

        st.markdown("<br>", unsafe_allow_html=True)
        category = st.selectbox("Feedback Category", [
            "General Experience",
            "User Interface & Design",
            "Performance & Reliability",
            "Customer Support",
            "Features & Functionality",
            "Pricing & Plans",
            "Other"
        ])

        feedback = st.text_area(
            "Your Feedback",
            placeholder="Tell us what you love, what could be better, or any ideas you have…",
            height=150
        )

        recommend = st.radio(
            "Would you recommend CorpPortal to a colleague?",
            ["Definitely Yes", "Probably Yes", "Not Sure", "Probably Not", "Definitely Not"],
            horizontal=True
        )

        follow_up = st.checkbox("I'm open to being contacted for further discussion")

        st.markdown("<br>", unsafe_allow_html=True)
        if st.button("Submit Feedback →", use_container_width=True):
            if not feedback.strip():
                st.error("Please write your feedback before submitting.")
            else:
                st.success("🎉 Thank you for your feedback! "
                            "It has been recorded and will be reviewed by our team.")
                st.balloons()

                st.markdown("<br>", unsafe_allow_html=True)
                st.markdown(f"""
                <div style='background:#F4F1EC; border-left:4px solid #C9A84C;
                             padding:16px 20px; border-radius:3px;
                             font-size:0.92rem; color:#6B7D8F; line-height:1.8'>
                    <strong style='color:#0D1B2A'>Summary</strong><br>
                    Rating: {rating}<br>
                    Category: {category}<br>
                    Recommend: {recommend}<br>
                    Follow-up: {'Yes' if follow_up else 'No'}
                </div>
                """, unsafe_allow_html=True)

        st.markdown('</div>', unsafe_allow_html=True)

    # Testimonials
    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown("### What Others Are Saying")
    st.markdown('<div class="gold-bar"></div>', unsafe_allow_html=True)

    testimonials = [
        ("Sarah K.", "Operations Director", "⭐⭐⭐⭐⭐",
         "CorpPortal transformed how our team collaborates. Absolutely indispensable."),
        ("Michael T.", "CTO", "⭐⭐⭐⭐⭐",
         "The reliability and support are second to none. Highly recommended."),
        ("Anita R.", "HR Manager", "⭐⭐⭐⭐",
         "Intuitive, fast, and our go-to platform for day-to-day operations."),
    ]
    cols = st.columns(3)
    for col, (person, title, stars, quote) in zip(cols, testimonials):
        with col:
            st.markdown(f"""
            <div class="card">
                <div style='font-size:1rem; margin-bottom:8px'>{stars}</div>
                <p style='color:#0D1B2A; font-style:italic; line-height:1.7;
                          font-size:0.95rem; margin-bottom:14px'>"{quote}"</p>
                <div style='font-weight:600; font-size:0.9rem'>{person}</div>
                <div style='color:#C9A84C; font-size:0.8rem; text-transform:uppercase;
                            letter-spacing:0.08em'>{title}</div>
            </div>
            """, unsafe_allow_html=True)