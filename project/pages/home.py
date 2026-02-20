
# import streamlit as st

# def render(navigate_to):
#     st.markdown("## 🔥 Incendio Intel")
#     st.write("AI-based Forest Fire Detection System")

#     if st.button("GET STARTED"):
#         navigate_to("select_state")




import streamlit as st

def render(navigate_to):
    st.markdown("""
    <div class="card center">
        <h1>🔥 Incendio Intel</h1>
        <h3>AI-Powered Forest Fire Detection</h3>
        <p>
        Early warning system using image analysis to detect forest fires
        and protect nature 🌲
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)
    if st.button("🚀 Get Started", use_container_width=True):
        navigate_to("select_state")
