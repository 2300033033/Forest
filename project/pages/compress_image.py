# import streamlit as st
# from utils.image_processor import compress_image, create_patch_visualization

# def render(navigate_to):
#     st.markdown("""
#         <style>
#         .compress-container {
#             max-width: 1000px;
#             margin: 2rem auto;
#             padding: 2rem;
#         }
#         .compress-title {
#             font-size: 2rem;
#             font-weight: 600;
#             text-align: center;
#             margin-bottom: 2rem;
#             color: #333;
#         }
#         </style>
#     """, unsafe_allow_html=True)

#     st.markdown('<div class="compress-container">', unsafe_allow_html=True)
#     st.markdown('<h2 class="compress-title">Compressed Image</h2>', unsafe_allow_html=True)

#     if st.session_state.uploaded_image is not None:
#         compressed = compress_image(st.session_state.uploaded_image, target_size=(224, 224))
#         st.session_state.compressed_image = compressed

#         patch_viz = create_patch_visualization(compressed, patch_size=16)

#         col1, col2 = st.columns(2)

#         with col1:
#             st.markdown("##### Original Compressed (224x224)")
#             st.image(compressed, use_container_width=True)

#         with col2:
#             st.markdown("##### Image 16x16 Patches")
#             st.image(patch_viz, use_container_width=True)

#         st.markdown("<br>", unsafe_allow_html=True)
#         st.info("Image has been compressed to 224x224 and divided into 16x16 patches for Vision Transformer processing")

#         st.markdown("<br>", unsafe_allow_html=True)

#         col_a, col_b, col_c = st.columns([1, 1, 1])
#         with col_b:
#             if st.button("NEXT", use_container_width=True, type="primary"):
#                 navigate_to('predict')
#     else:
#         st.warning("No image uploaded. Please go back and upload an image.")
#         if st.button("Go Back"):
#             navigate_to('upload_image')

#     st.markdown('</div>', unsafe_allow_html=True)






import streamlit as st
from utils.image_processor import compress_image, create_patch_visualization

def render(navigate_to):
    st.markdown("## 🧩 Image Compression")

    if st.session_state.uploaded_image is None:
        st.warning("No image uploaded")
        return

    compressed = compress_image(st.session_state.uploaded_image)
    st.session_state.compressed_image = compressed

    patches = create_patch_visualization(compressed)

    col1, col2 = st.columns(2)
    col1.image(compressed, caption="224x224 Image", use_container_width=True)
    col2.image(patches, caption="16x16 Patches", use_container_width=True)

    if st.button("PREDICT"):
        navigate_to("predict")
