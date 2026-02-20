# import streamlit as st

# def render(navigate_to, supabase):
#     st.markdown("""
#         <style>
#         .state-container {
#             max-width: 600px;
#             margin: 3rem auto;
#             padding: 2rem;
#         }
#         .state-title {
#             font-size: 2rem;
#             font-weight: 600;
#             text-align: center;
#             margin-bottom: 2rem;
#             color: #333;
#         }
#         </style>
#     """, unsafe_allow_html=True)

#     col1, col2, col3 = st.columns([1, 2, 1])

#     with col2:
#         st.markdown('<div class="state-container">', unsafe_allow_html=True)
#         st.markdown('<h2 class="state-title">Select State</h2>', unsafe_allow_html=True)

#         try:
#             response = supabase.table('states').select('*').order('name').execute()
#             states = [state['name'] for state in response.data]

#             selected = st.selectbox(
#                 "Choose a state to monitor",
#                 options=states,
#                 index=0 if not st.session_state.selected_state else states.index(st.session_state.selected_state) if st.session_state.selected_state in states else 0,
#                 label_visibility="collapsed"
#             )

#             st.session_state.selected_state = selected

#             st.markdown("<br>", unsafe_allow_html=True)

#             col_a, col_b, col_c = st.columns([1, 1, 1])
#             with col_b:
#                 if st.button("NEXT", use_container_width=True, type="primary"):
#                     navigate_to('upload_image')

#         except Exception as e:
#             st.error(f"Error loading states: {str(e)}")

#         st.markdown('</div>', unsafe_allow_html=True)











import streamlit as st

def render(navigate_to, supabase):
    st.markdown("## 🌍 Select State")

    if supabase is None:
        states = ["Andhra Pradesh", "Telangana", "Karnataka"]
    else:
        response = supabase.table("states").select("*").execute()
        states = [s["name"] for s in response.data]

    selected = st.selectbox("Choose State", states)
    st.session_state.selected_state = selected

    if st.button("NEXT"):
        navigate_to("upload_image")
