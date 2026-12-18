import streamlit as st


def init_session():
    st.session_state.setdefault("logged_in", False)
    st.session_state.setdefault("username", None)
    st.session_state.setdefault("role", None)


def log_in(username, role):
    st.session_state["logged_in"] = True
    st.session_state["username"] = username
    st.session_state["role"] = role


def log_out():
    st.session_state.clear()


def require_login():
    init_session()

    if not st.session_state["logged_in"]:
        st.warning("Please log in first. Open the main page.")
        st.stop()

    st.sidebar.write(
        "Logged in as",
        st.session_state["username"]
    )