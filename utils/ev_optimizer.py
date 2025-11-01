import streamlit as st

def highlight_ev(ev):
    if ev > 0.3:
        st.markdown(f"<span style='color:green;'>✅ EV: {ev:.2f}</span>", unsafe_allow_html=True)
    elif ev > 0.15:
        st.markdown(f"<span style='color:orange;'>⚠️ EV: {ev:.2f}</span>", unsafe_allow_html=True)
    else:
        st.markdown(f"<span style='color:red;'>❌ EV: {ev:.2f}</span>", unsafe_allow_html=True)
