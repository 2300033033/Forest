# import streamlit as st
# from PIL import Image
# import io

# def render(navigate_to):
#     st.markdown("""
#         <style>
#         .upload-container {
#             max-width: 800px;
#             margin: 2rem auto;
#             padding: 2rem;
#         }
#         .upload-title {
#             font-size: 2rem;
#             font-weight: 600;
#             text-align: center;
#             margin-bottom: 2rem;
#             color: #333;
#         }
#         </style>
#     """, unsafe_allow_html=True)

#     st.markdown('<div class="upload-container">', unsafe_allow_html=True)
#     st.markdown(f'<h2 class="upload-title">Upload Forest Image - {st.session_state.selected_state}</h2>', unsafe_allow_html=True)

#     uploaded_file = st.file_uploader(
#         "Choose a forest image",
#         type=['png', 'jpg', 'jpeg'],
#         label_visibility="collapsed"
#     )

#     if uploaded_file is not None:
#         image = Image.open(uploaded_file)
#         st.session_state.uploaded_image = image

#         col1, col2, col3 = st.columns([1, 2, 1])
#         with col2:
#             st.image(image, caption="Uploaded Image", use_container_width=True)

#         st.markdown("<br>", unsafe_allow_html=True)

#         col_a, col_b, col_c = st.columns([1, 1, 1])
#         with col_b:
#             if st.button("COMPRESS INTO 224*224", use_container_width=True, type="primary"):
#                 navigate_to('compress_image')

#     elif st.session_state.uploaded_image is not None:
#         col1, col2, col3 = st.columns([1, 2, 1])
#         with col2:
#             st.image(st.session_state.uploaded_image, caption="Uploaded Image", use_container_width=True)

#         st.markdown("<br>", unsafe_allow_html=True)

#         col_a, col_b, col_c = st.columns([1, 1, 1])
#         with col_b:
#             if st.button("COMPRESS INTO 224*224", use_container_width=True, type="primary"):
#                 navigate_to('compress_image')

#     st.markdown('</div>', unsafe_allow_html=True)







import streamlit as st
from PIL import Image

def render(navigate_to):
    st.markdown(f"## 📷 Upload Image ({st.session_state.selected_state})")

    file = st.file_uploader("Upload forest image", ["jpg", "png", "jpeg"])

    if file:
        image = Image.open(file)
        st.session_state.uploaded_image = image
        st.image(image, use_container_width=True)

        if st.button("COMPRESS"):
            navigate_to("compress_image")
