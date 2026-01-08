import streamlit as st
import pickle
import pandas as pd
from datetime import datetime
import matplotlib.pyplot as plt

from reportlab.platypus import SimpleDocTemplate, Paragraph, Image
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.pagesizes import A4
from io import BytesIO


from src.components.prediction_pipeline import PredictionPipeline
from src.components.media_integrity import MediaIntegrityAnalysis


# ================= Page Config =================
st.set_page_config(
    page_title="Fake News Detection",
    page_icon="📰",
    layout="centered"
)

# ================= Dark Mode Toggle =================
theme = st.sidebar.radio("🌗 Theme Mode", ["Light", "Dark"])

if theme == "Dark":
    st.markdown(
        """
        <style>
        /* Main background */
        .stApp {
            background-color: #0e1117;
            color: #ffffff;
        }

        /* Sidebar */
        section[data-testid="stSidebar"] {
            background-color: #161b22;
        }

        /* Text areas and inputs */
        textarea, input {
            background-color: #262730 !important;
            color: #ffffff !important;
        }

        /* Buttons */
        button {
            background-color: #238636 !important;
            color: white !important;
            border-radius: 6px;
        }

        /* Headings */
        h1, h2, h3, h4, h5, h6, label, p {
            color: #ffffff !important;
        }

        /* Dataframe background */
        .stDataFrame {
            background-color: #0e1117;
        }

        /* Progress bar */
        div[role="progressbar"] > div {
            background-color: #238636 !important;
        }
        </style>
        """,
        unsafe_allow_html=True
    )


# ================= Load Artifacts =================
with open("artifacts/vectorizer.pkl", "rb") as f:
    vectorizer = pickle.load(f)

predictor = PredictionPipeline(vectorizer=vectorizer)
integrity_checker = MediaIntegrityAnalysis()


# ================= Sidebar =================
st.sidebar.title("ℹ️ Project Info")
st.sidebar.write("""
**Fake News Detection & Media Integrity Analysis**

🔹 Model: Logistic Regression  
🔹 Accuracy: 98.66%  
🔹 NLP: TF-IDF  
🔹 UI: Streamlit
""")

# ================= Main UI =================
st.title("📰 Fake News Detection & Media Integrity Analysis")
st.write(
    "Analyze news articles to determine whether they are **Fake or Real**, "
    "along with **confidence**, **trust**, and **risk level**."
)

# ================= Example News Buttons =================
st.subheader("🧪 Try Example News")

col1, col2 = st.columns(2)

if col1.button("🧪 Fake News Example"):
    st.session_state.news_text = (
        "Breaking: Government confirms aliens have landed on Earth secretly."
    )

if col2.button("🧪 Real News Example"):
    st.session_state.news_text = (
        "The Indian government on Tuesday announced a new national education policy aimed at improving digital literacy among school and college students. Officials from the Ministry of Education said the initiative will be implemented in phases starting next year, according to a government statement."
    )

# 10 real news examples:
# The Indian government on Monday announced a new education policy focused on improving digital literacy among school and college students. Officials from the Ministry of Education said the initiative will be rolled out nationwide in phases beginning next year.
# The World Health Organization said on Tuesday that vaccination programs remain critical in preventing the spread of infectious diseases. Health officials emphasized the need for continued public awareness and international cooperation.
# Global stock markets edged higher on Wednesday as investors reacted to easing inflation data and positive economic indicators. Analysts said market sentiment improved following recent policy announcements.
# The United States Senate passed a bipartisan infrastructure bill on Thursday, allocating funding for transportation, energy, and broadband development, according to official congressional records.
# Environmental agencies reported a decline in air pollution levels in major cities following the implementation of stricter emission standards. Officials said continued monitoring would be necessary to maintain long-term improvements.
# Leading technology firms announced new investments in artificial intelligence research, aiming to improve automation and data security. Industry experts said the move reflects growing demand for advanced digital solutions.
# Government officials on Monday inaugurated a new national highway project in Andhra Pradesh aimed at improving connectivity between major cities. According to the Ministry of Road Transport and Highways, the project is expected to significantly reduce travel time and boost regional economic growth

# ================= Text Input =================
news_text = st.text_area(
    "✍️ Paste News Content Here:",
    height=200,
    value=st.session_state.get("news_text", "")
)

# ================= CSV Upload =================
# st.subheader("📂 Upload CSV File")
# uploaded_file = st.file_uploader("Upload CSV with a 'text' column", type=["csv"])

# if uploaded_file:
#     df = pd.read_csv(uploaded_file)
#     st.write("📄 Uploaded Data Preview")
#     st.dataframe(df.head())

#     if "text" not in df.columns:
#         st.error("CSV must contain a 'text' column")
#     else:
#         news_text = df["text"].iloc[0]
#         st.info("Using first news article from CSV for prediction")

# ================= Analyze Button =================
if st.button("🔍 Analyze News"):
    if news_text.strip() == "":
        st.warning("⚠️ Please enter or upload news content.")
    else:
        with st.spinner("Analyzing news..."):
            result = predictor.predict(news_text)
            integrity = integrity_checker.analyze(
                result["prediction"],
                result["confidence"]
            )

        st.markdown("## 📊 Analysis Result")

        # Prediction
        if integrity["prediction"] == "FAKE":
            st.error(f"📰 Prediction: {integrity['prediction']}")
        else:
            st.success(f"📰 Prediction: {integrity['prediction']}")

        # Confidence
        st.markdown("### 🔢 Confidence")
        st.progress(int(integrity["confidence"]))
        st.write(f"**{integrity['confidence']} %**")

        # Trust & Risk
        col1, col2 = st.columns(2)
        with col1:
            st.info(f"🔐 Trust Level: {integrity['trust_level']}")
        with col2:
            st.warning(f"⚠️ Risk Level: {integrity['risk_level']}")

            # ================= Pie Chart Visualization =================
        st.markdown("### 🥧 Prediction Confidence Distribution")

        confidence = integrity["confidence"]

        if integrity["prediction"] == "REAL":
            real_prob = confidence
            fake_prob = 100 - confidence
        else:
            fake_prob = confidence
            real_prob = 100 - confidence

        labels = ['Real News', 'Fake News']
        sizes = [real_prob, fake_prob]

        fig, ax = plt.subplots()
        ax.pie(
            sizes,
            labels=labels,
            autopct='%1.1f%%',
            startangle=90
        )
        ax.axis('equal')  # Equal aspect ratio makes pie circular
        ax.set_title("Prediction Confidence")

        st.pyplot(fig)

        chart_buffer = BytesIO()
        fig.savefig(
            chart_buffer,
            format="png",
            bbox_inches="tight",
            facecolor=fig.get_facecolor()
        )
        chart_buffer.seek(0)

        # ================= PDF Report with Chart =================
        st.markdown("### 📥 Download Result Report (PDF)")

        pdf_buffer = BytesIO()
        doc = SimpleDocTemplate(pdf_buffer, pagesize=A4)
        styles = getSampleStyleSheet()
        content = []

        content.append(Paragraph("<b>Fake News Detection Report</b>", styles["Title"]))
        content.append(Paragraph(f"<b>Prediction:</b> {integrity['prediction']}", styles["Normal"]))
        content.append(Paragraph(f"<b>Confidence:</b> {integrity['confidence']} %", styles["Normal"]))
        content.append(Paragraph(f"<b>Trust Level:</b> {integrity['trust_level']}", styles["Normal"]))
        content.append(Paragraph(f"<b>Risk Level:</b> {integrity['risk_level']}", styles["Normal"]))
        content.append(Paragraph(f"<b>Date:</b> {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}", styles["Normal"]))

        content.append(Paragraph("<br/><b>Prediction Confidence Chart</b>", styles["Heading2"]))

        chart_img = Image(chart_buffer, width=400, height=300)
        content.append(chart_img)

        doc.build(content)
        pdf_buffer.seek(0)

        st.download_button(
            label="⬇️ Download Full Result (PDF)",
            data=pdf_buffer,
            file_name="fake_news_analysis_report.pdf",
            mime="application/pdf"
        )
        st.caption(
            "📊 The PDF file contains both the analysis summary and the pie chart visualization."
        )



        # ================= Downloadable Report =================
        st.markdown("### 📥 Download Result")

        report_text = f"""
Fake News Detection Report
--------------------------
Prediction   : {integrity['prediction']}
Confidence   : {integrity['confidence']} %
Trust Level  : {integrity['trust_level']}
Risk Level   : {integrity['risk_level']}
Date         : {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
"""

        st.download_button(
            label="⬇️ Download Report",
            data=report_text,
            file_name="fake_news_analysis_report.txt",
            mime="text/plain"
        )

        st.caption(
            "⚠️ This system evaluates linguistic patterns and credibility indicators. "
            "It does not perform real-time fact verification."
        )

