
import streamlit as st
import pandas as pd
import qrcode
from PIL import Image
import io, os

# === Virgin Atlantic Theme ===
PRIMARY = "#8C1D40"   # Virgin Red
BG = "#F2F2F2"        # Light Grey
ACCENT = "#FFD100"    # Gold

st.set_page_config(page_title="Virgin Atlantic • Cabin Materials", layout="wide")

st.markdown(f"""
<style>
:root {{
  --primary: {PRIMARY};
  --bg: {BG};
  --accent: {ACCENT};
}}
.stApp {{
  background: var(--bg);
  color: #111;
  font-family: Inter, -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Arial, sans-serif;
}}
h1,h2,h3,h4 {{ color: var(--primary); }}
/* Metric cards */
.block-container {{ padding-top: 2rem; }}
.metric-card {{
  background: #fff;
  border-radius: 14px;
  padding: 16px 18px;
  box-shadow: 0 2px 12px rgba(0,0,0,.08);
  border: 1px solid rgba(0,0,0,.04);
}}
label.css-16idsys, .stSelectbox label {{ color:#333 !important; font-weight:600; }}
/* Buttons */
.stButton>button {{
  background: var(--primary) !important;
  color: white !important;
  border: none; border-radius: 10px;
  padding: .6rem 1rem;
}}
/* Tables */
table {{ background:#fff !important; border-radius: 10px; overflow:hidden; }}
</style>
""", unsafe_allow_html=True)

st.title("✈️ Virgin Atlantic — Cabin Materials")

# Load data (relative path for Streamlit Cloud safety)
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
csv_path = os.path.join(BASE_DIR, "cabin_materials.csv")
df = pd.read_csv(csv_path)

# Sidebar filter
with st.sidebar:
    st.header("Filter")
    part = st.selectbox("Select material", df["material"])
    st.markdown("---")
    st.caption("Theme: Virgin Atlantic colours")
    st.markdown(f"<div style='background:{PRIMARY};height:8px;border-radius:6px;'></div>", unsafe_allow_html=True)

row = df[df["material"] == part].iloc[0]

# Top metrics
m1, m2, m3, m4 = st.columns(4, gap="large")
with m1:
    st.markdown('<div class="metric-card">', unsafe_allow_html=True)
    st.metric("Weight (kg)", int(row["weight_kg"]))
    st.markdown("</div>", unsafe_allow_html=True)
with m2:
    st.markdown('<div class="metric-card">', unsafe_allow_html=True)
    st.metric("Avg Recyclable (%)", int(row["avg_recyclable_pct"]))
    st.markdown("</div>", unsafe_allow_html=True)
with m3:
    st.markdown('<div class="metric-card">', unsafe_allow_html=True)
    st.metric("Est CO₂ Saved (kg)", int(row["est_co2_saved_kg"]))
    st.markdown("</div>", unsafe_allow_html=True)
with m4:
    st.markdown('<div class="metric-card">', unsafe_allow_html=True)
    st.metric("Number of Components", int(row["num_components"]))
    st.markdown("</div>", unsafe_allow_html=True)

# Details
st.subheader("Material Details")
detail_cols = ["cabin_material","composition","certifications","repair_history","end_of_life"]
pretty = ["Cabin Material","Composition","Certifications","Repair/Refurb History","End-of-Life Guidance"]
detail_df = pd.DataFrame({"Property": pretty, "Value": [row[c] for c in detail_cols]})
st.dataframe(detail_df, use_container_width=True, hide_index=True)

# QR Code (Digital Passport / Virgin Marketplace)
st.subheader("Digital Passport")
qr_url = str(row["qr_url"])
qr = qrcode.QRCode(version=1, box_size=8, border=3)
qr.add_data(qr_url); qr.make(fit=True)
img = qr.make_image(fill_color="black", back_color="white")
buf = io.BytesIO(); img.save(buf, format="PNG"); buf.seek(0)
c1, c2 = st.columns([1,2])
with c1:
    st.image(buf, caption="Scan to open in Virgin Marketplace", width=180)
with c2:
    st.write("**Target URL:**")
    st.code(qr_url)

# Optional: show all parts table
with st.expander("View all parts table"):
    st.dataframe(df, use_container_width=True)
