import streamlit as st
import pandas as pd

from reputation import calculate_reputation, get_status, self_heal
from blockchain import add_to_blockchain, blockchain
from dashboard import show_dashboard
from text_analysis import analyze_text
from image_detection import detect_ai_image
import storage

# ---------------- CONFIG ----------------
st.set_page_config(
    page_title="Fake Profile Prevention Dashboard",
    layout="wide"
)

# ---------------- SIDEBAR ----------------
role = st.sidebar.selectbox(
    "Select Role",
    ["User Dashboard", "Admin Dashboard"]
)

# ================= USER DASHBOARD =================
if role == "User Dashboard":

    st.title("👤 User Profile Verification")

    with st.form("profile_form"):

        name = st.text_input("User Name")

        email = st.text_input("Email")

        posts = st.number_input(
            "Number of Posts",
            0,
            1000
        )

        friends = st.number_input(
            "Number of Friends",
            0,
            5000
        )

        profile_age = st.number_input(
            "Profile Age (days)",
            0,
            5000
        )

        bio = st.text_area(
            "Profile Bio"
        )

        profile_image = st.file_uploader(
            "Upload Profile Picture",
            type=["jpg", "jpeg", "png"]
        )

        submit = st.form_submit_button(
            "Verify Profile"
        )

    if submit:

        profile = {
            "name": name,
            "email": email,
            "posts": posts,
            "friends": friends,
            "profile_age": profile_age,
            "bio": bio,
            "profile_image": profile_image.name if profile_image else ""
        }

        score, reasons = calculate_reputation(profile)

        # NLP Text Analysis
        suspicious_words = analyze_text(bio)

        if suspicious_words:
            score -= 15
            reasons.append(
                f"Suspicious keywords found: {', '.join(suspicious_words)}"
            )

        # AI Image Detection
        if detect_ai_image(profile_image):
            score -= 20
            reasons.append(
                "Possible AI-generated profile image detected"
            )

        if score < 0:
            score = 0

        status = get_status(score)

        add_to_blockchain({
            "user": email,
            "score": score,
            "status": status
        })

        user_record = {
            **profile,
            "score": score,
            "status": status,
            "reasons": ", ".join(reasons)
        }

        if status != "GENUINE":
            st.session_state.alerts.append(
                f"⚠️ Verification required for {email}"
            )

        st.session_state.users.append(
            user_record
        )

        st.success(
            "Profile Evaluated Successfully!"
        )

        st.metric(
            "Reputation Score",
            score
        )

        st.write(
            "**Profile Status:**",
            status
        )

        st.write(
            "### Explainable AI Reason"
        )

        if reasons:
            for r in reasons:
                st.write("•", r)
        else:
            st.write(
                "No risk factors detected"
            )

# ================= ADMIN DASHBOARD =================
if role == "Admin Dashboard":

    st.title("🛡️ Moderator Dashboard")

    if not st.session_state.users:

        st.warning(
            "No profiles evaluated yet."
        )

    else:

        df = pd.DataFrame(
            st.session_state.users
        )

        # Dashboard Analytics
        show_dashboard(df)

        st.subheader(
            "📋 User Profiles"
        )

        st.dataframe(df)

        st.subheader(
            "🚨 Alerts"
        )

        if st.session_state.alerts:

            for alert in st.session_state.alerts:
                st.error(alert)

        else:

            st.success(
                "No pending alerts"
            )

        st.subheader(
            "🔁 Self-Healing Reputation"
        )

        selected = st.selectbox(
            "Select User Email",
            df["email"]
        )

        if st.button(
            "Apply Self-Healing"
        ):

            for user in st.session_state.users:

                if user["email"] == selected:

                    user["score"] = self_heal(
                        user["score"]
                    )

                    user["status"] = get_status(
                        user["score"]
                    )

                    add_to_blockchain({
                        "user": user["email"],
                        "updated_score": user["score"],
                        "status": user["status"]
                    })

                    st.success(
                        "Reputation Updated"
                    )

        st.subheader(
            "⛓️ Blockchain Audit Log"
        )

        st.json(blockchain)

# ---------------- FOOTER ----------------
st.markdown("---")

st.caption(
    "Advanced Fake Profile Prevention System | IPD Extension"
)