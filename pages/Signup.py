  import streamlit as st
import re

def is_valid_email(email):
    return re.match(r"[^@]+@[^@]+\.[^@]+", email) is not None

def show():
    st.markdown("## Create an Account")
    st.markdown('<div class="gold-bar"></div>', unsafe_allow_html=True)

    col, _ = st.columns([1.6, 1])
    with col:
        st.markdown('<div class="card">', unsafe_allow_html=True)

        st.markdown("#### Join CorpPortal")
        st.markdown("<p style='color:#6B7D8F; margin-top:-8px; margin-bottom:20px;'>"
                    "Create your enterprise account in seconds.</p>", unsafe_allow_html=True)

        c1, c2 = st.columns(2)
        with c1:
            first_name = st.text_input("First Name", placeholder="John")
        with c2:
            last_name = st.text_input("Last Name", placeholder="Smith")

        email = st.text_input("Work Email", placeholder="john.smith@company.com")
        company = st.text_input("Company / Organisation", placeholder="Acme Corp")

        role = st.selectbox("Your Role", [
            "Select your role…",
            "Executive / C-Suite",
            "Manager / Team Lead",
            "Developer / Engineer",
            "Designer / Creative",
            "Sales / Marketing",
            "Operations",
            "Other"
        ])

        password = st.text_input("Password", type="password",
                                  placeholder="Min. 8 characters")
        confirm  = st.text_input("Confirm Password", type="password",
                                  placeholder="Re-enter password")

        agree = st.checkbox("I agree to the Terms of Service and Privacy Policy")
        st.markdown("<br>", unsafe_allow_html=True)

        if st.button("Create Account →", use_container_width=True):
            errors = []
            if not first_name or not last_name:
                errors.append("Full name is required.")
            if not is_valid_email(email):
                errors.append("A valid work email is required.")
            if role == "Select your role…":
                errors.append("Please select your role.")
            if len(password) < 8:
                errors.append("Password must be at least 8 characters.")
            if password != confirm:
                errors.append("Passwords do not match.")
            if not agree:
                errors.append("You must agree to the Terms of Service.")

            if errors:
                for e in errors:
                    st.error(e)
            else:
                st.success(f"Account created successfully! Welcome, **{first_name}**. "
                            "Please sign in to continue.")

        st.markdown('</div>', unsafe_allow_html=True)
