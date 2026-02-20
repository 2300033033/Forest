

import streamlit as st
import datetime
from utils.model import predict_fire
from utils.alert import save_alert


def render(navigate_to, supabase):
    st.markdown("## 🤖 Prediction")

    # Initialize session safely
    if "prediction_result" not in st.session_state:
        st.session_state.prediction_result = None

    if "alert_sent" not in st.session_state:
        st.session_state.alert_sent = False

    # Check image
    if st.session_state.get("compressed_image") is None:
        st.warning("⚠ Please upload an image first.")
        return

    image = st.session_state.compressed_image
    st.image(image, use_container_width=True)

    # 🚀 RUN MODEL BUTTON
    if st.button("RUN MODEL"):
        result = predict_fire(image)

        # Prevent None unpack error
        if result is not None:
            pred, conf = result
            st.session_state.prediction_result = (pred, conf)
            st.session_state.alert_sent = False

            # 🚨 BACKEND ALERT STORAGE (REAL)
            if pred == "FIRE" and not st.session_state.alert_sent:
                save_alert(
                    risk="HIGH FIRE RISK",
                    location=st.session_state.get("selected_state", "Forest Region"),
                    image_name="uploaded_image"
                )
                st.session_state.alert_sent = True

    # 📊 SHOW RESULT (SAFE BLOCK)
    if st.session_state.prediction_result is not None:
        pred, conf = st.session_state.prediction_result

        if pred == "FIRE":
            st.error(f"🔥 FIRE DETECTED ({conf:.2f}%)")
            st.warning("🚨 Alert Stored & Visible to Admin / Forest Officer")
        else:
            st.success(f"✅ NO FIRE ({conf:.2f}%)")

    # 🔄 RESET BUTTON
    if st.button("NEW CHECK"):
        st.session_state.clear()
        navigate_to("home")



# import streamlit as st
# from utils.alert import save_alert
# from utils.model import predict_fire
# import datetime

# def render(navigate_to, supabase):
#     st.markdown("## 🤖 Prediction")

#     image = st.session_state.compressed_image
#     st.image(image, use_container_width=True)

#     if st.button("RUN MODEL"):
#         pred, conf = predict_fire(image)

#         st.session_state.prediction_result = (pred, conf)

#         if supabase:
#             try:
#                 supabase.table("fire_detections").insert({
#                     "state": st.session_state.selected_state,
#                     "prediction": pred,
#                     "confidence": conf,
#                     "time": datetime.datetime.now().isoformat()
#                 }).execute()
#             except:
#                 pass

#     if st.session_state.prediction_result:
#         pred, conf = st.session_state.prediction_result

#         if pred == "FIRE":
#             st.error(f"🔥 FIRE DETECTED ({conf:.2f}%)")
# st.warning("🚨 Alert Sent to Forest Office (User → Admin → Forest Office)")
#         else:
#             st.success(f"✅ NO FIRE ({conf:.2f}%)")

#         if st.button("NEW CHECK"):
#             st.session_state.clear()
#             navigate_to("home")













# import streamlit as st
# import datetime
# from utils.model import predict_fire
# from utils.alert import save_alert


# def render(navigate_to, supabase):
#     st.markdown("## 🤖 Prediction")

#     # Safe session initialization
#     if "prediction_result" not in st.session_state:
#         st.session_state.prediction_result = None

#     if "alert_sent" not in st.session_state:
#         st.session_state.alert_sent = False

#     # Check image availability
#     if st.session_state.get("compressed_image") is None:
#         st.warning("⚠ Please upload and compress an image first.")
#         return

#     image = st.session_state.compressed_image
#     st.image(image, use_container_width=True)

#     # RUN MODEL
#     if st.button("RUN MODEL"):
#         result = predict_fire(image)

#         # 🔥 THIS LINE PREVENTS YOUR ERROR
#         if result is None:
#             st.error("Model returned None.")
#             return

#         pred, conf = result  # Safe unpack now

#         st.session_state.prediction_result = (pred, conf)
#         st.session_state.alert_sent = False

#         # 🚨 Alert system (Demo Role Based)
#         if pred == "FIRE" and not st.session_state.alert_sent:
#             save_alert(
#                 risk="🔥 High",
#                 location=st.session_state.get("selected_state", "Forest Region"),
#                 image_name="uploaded_image"
#             )
#             st.session_state.alert_sent = True

#     # SHOW RESULT SAFELY (NO CRASH)
#     if st.session_state.get("prediction_result") is not None:
#         pred, conf = st.session_state.prediction_result

#         if pred == "FIRE":
#             st.error(f"🔥 FIRE DETECTED ({conf:.2f}%)")
#             st.warning("🚨 Alert Sent to Forest Office (User → Admin → Forest Office)")
#         else:
#             st.success(f"✅ NO FIRE ({conf:.2f}%)")

#     # RESET BUTTON
#     if st.button("NEW CHECK"):
#         st.session_state.clear()
#         navigate_to("home")