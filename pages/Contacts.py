  import streamlit as st
import re

def is_valid_email(email):
    return re.match(r"[^@]+@[^@]+\.[^@]+", email) is not None

def show():
    st.markdown("## Contact Us")
    st.markdown('<div class="gold-bar"></div>', unsafe_allow_html=True)

    left, right = st.columns([1.5, 1])

    with left:
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.markdown("#### Send Us a Message")
        st.markdown("<p style='color:#6B7D8F; margin-top:-8px; margin-bottom:20px;'>"
                    "Our team responds within one business day.</p>",
                    unsafe_allow_html=True)

        c1, c2 = st.columns(2)
        with c1:
            name = st.text_input("Full Name", placeholder="Jane Doe")
        with c2:
            email = st.text_input("Email Address", placeholder="jane@company.com")

        subject = st.selectbox("Subject", [
            "General Inquiry",
            "Sales & Pricing",
            "Technical Support",
            "Partnership Opportunity",
            "Press & Media",
            "Other"
        ])

        message = st.text_area("Message", placeholder="Write your message here…",
                                height=160)

        st.markdown("<br>", unsafe_allow_html=True)
        if st.button("Send Message →", use_container_width=True):
            errors = []
            if not name.strip():
                errors.append("Please enter your name.")
            if not is_valid_email(email):
                errors.append("Please enter a valid email.")
            if not message.strip():
                errors.append("Message cannot be empty.")

            if errors:
                for e in errors:
                    st.error(e)
            else:
                st.success("✅ Message sent! We'll be in touch shortly.")

        st.markdown('</div>', unsafe_allow_html=True)

    with right:
        st.markdown("""
        <div class="card">
            <h4 style='margin-top:0'>Our Offices</h4>

            <p style='margin-bottom:4px'><strong>🏢 Headquarters</strong></p>
            <p style='color:#6B7D8F; font-size:0.93rem; line-height:1.6; margin-top:0'>
                1 Enterprise Plaza, Suite 4200<br>
                New York, NY 10001, USA
            </p>

            <p style='margin-bottom:4px'><strong>🌍 EMEA Office</strong></p>
            <p style='color:#6B7D8F; font-size:0.93rem; line-height:1.6; margin-top:0'>
                25 Finsbury Square<br>
                London, EC2A 1AF, UK
            </p>

            <p style='margin-bottom:4px'><strong>🌏 APAC Office</strong></p>
            <p style='color:#6B7D8F; font-size:0.93rem; line-height:1.6; margin-top:0'>
                8 Marina Boulevard, #32-01<br>
                Singapore 018981
            </p>
        </div>

        <div class="card">
            <h4 style='margin-top:0'>Direct Contacts</h4>
            <p style='color:#6B7D8F; font-size:0.93rem; line-height:2'>
                📧 <strong>General:</strong> hello@corpportal.com<br>
                📧 <strong>Support:</strong> support@corpportal.com<br>
                📧 <strong>Sales:</strong> sales@corpportal.com<br>
                📞 <strong>Phone:</strong> +1 (800) 123-4567<br>
                🕘 <strong>Hours:</strong> Mon–Fri, 9 AM – 6 PM EST
            </p>
        </div>
        """, unsafe_allow_html=True)
