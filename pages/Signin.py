
import streamlit as st

def show():
    st.markdown("## Sign In")
    st.markdown('<div class="gold-bar"></div>', unsafe_allow_html=True)

    col, _ = st.columns([1.6, 1])
    with col:
        st.markdown('<div class="card">', unsafe_allow_html=True)

        st.markdown("#### Access Your Account")
        st.markdown("<p style='color:#6B7D8F; margin-top:-8px; margin-bottom:20px;'>"
                    "Enter your credentials to continue.</p>", unsafe_allow_html=True)

        email = st.text_input("Email Address", placeholder="you@company.com")
        password = st.text_input("Password", type="password", placeholder="••••••••")

        remember = st.checkbox("Remember me on this device")
        st.markdown("<br>", unsafe_allow_html=True)

        if st.button("Sign In →", use_container_width=True):
            if not email or not password:
                st.error("Please fill in both fields.")
            elif "@" not in email:
                st.error("Please enter a valid email address.")
            else:
                st.success(f"Welcome back! Signed in as **{email}**.")
                st.session_state["logged_in"] = True
                st.session_state["user_email"] = email

        st.markdown("<br>", unsafe_allow_html=True)
        st.markdown("""
            <div style='text-align:center; font-size:0.88rem; color:#6B7D8F;'>
                Don't have an account?&nbsp;
                <span style='color:#C9A84C; font-weight:600;'>Sign Up</span>
                &nbsp;from the sidebar.
            </div>
        """, unsafe_allow_html=True)

        st.markdown('</div>', unsafe_allow_html=True)