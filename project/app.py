
# import streamlit as st
# import os, sys
# from dotenv import load_dotenv
# from supabase import create_client

# sys.path.append(os.path.dirname(__file__))

# from pages import home, select_state, upload_image, compress_image, predict

# load_dotenv()

# st.set_page_config(
#     page_title="Incendio Intel",
#     page_icon="🔥",
#     layout="wide"
# )

# st.write("🔥 App Loaded Successfully")

# def init_supabase():
#     url = os.getenv("SUPABASE_URL")
#     key = os.getenv("SUPABASE_ANON_KEY")

#     if not url or not key:
#         st.warning("Supabase not configured. Running offline.")
#         return None

#     return create_client(url, key)

# supabase = init_supabase()

# if "page" not in st.session_state:
#     st.session_state.page = "home"
# if "selected_state" not in st.session_state:
#     st.session_state.selected_state = None
# if "uploaded_image" not in st.session_state:
#     st.session_state.uploaded_image = None
# if "compressed_image" not in st.session_state:
#     st.session_state.compressed_image = None
# if "prediction_result" not in st.session_state:
#     st.session_state.prediction_result = None

# def navigate_to(page):
#     st.session_state.page = page
#     st.rerun()

# if st.session_state.page == "home":
#     home.render(navigate_to)

# elif st.session_state.page == "select_state":
#     select_state.render(navigate_to, supabase)

# elif st.session_state.page == "upload_image":
#     upload_image.render(navigate_to)

# elif st.session_state.page == "compress_image":
#     compress_image.render(navigate_to)

# elif st.session_state.page == "predict":
#     predict.render(navigate_to, supabase)














import streamlit as st
import os, sys
from dotenv import load_dotenv

sys.path.append(os.path.dirname(__file__))
from pages import home, select_state, upload_image, compress_image, predict

load_dotenv()

st.set_page_config(
    page_title="Incendio Intel",
    page_icon="🔥",
    layout="wide"
)

st.markdown("""
<style>
body {
    background: linear-gradient(135deg, #0f2027, #203a43, #2c5364);
}
.block-container {
    padding-top: 2rem;
}
.card {
    background: #ffffff;
    padding: 2rem;
    border-radius: 20px;
    box-shadow: 0 20px 40px rgba(0,0,0,0.2);
}
.center {
    text-align: center;
}
</style>
""", unsafe_allow_html=True)

if "page" not in st.session_state:
    st.session_state.page = "home"
if "selected_state" not in st.session_state:
    st.session_state.selected_state = None
if "uploaded_image" not in st.session_state:
    st.session_state.uploaded_image = None
if "compressed_image" not in st.session_state:
    st.session_state.compressed_image = None
if "prediction_result" not in st.session_state:
    st.session_state.prediction_result = None

def navigate_to(page):
    st.session_state.page = page
    st.rerun()

if st.session_state.page == "home":
    home.render(navigate_to)
elif st.session_state.page == "select_state":
    select_state.render(navigate_to, None)
elif st.session_state.page == "upload_image":
    upload_image.render(navigate_to)
elif st.session_state.page == "compress_image":
    compress_image.render(navigate_to)
elif st.session_state.page == "predict":
    predict.render(navigate_to, None)
