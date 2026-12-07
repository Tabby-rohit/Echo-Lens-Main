import base64
from pathlib import Path
import streamlit as st

_LOGO_PATH = Path(__file__).resolve().parent.parent / "assets" / "echolens_logo.svg"


def _get_logo_data_uri() -> str:
    svg_bytes = _LOGO_PATH.read_bytes()
    b64 = base64.b64encode(svg_bytes).decode("ascii")
    return f"data:image/svg+xml;base64,{b64}"


def header_home():
    logo_uri = _get_logo_data_uri()

    st.markdown(f"""
        <div style="display:flex; flex-direction:column; align-items:center; justify-content:center; margin-bottom:28px; margin-top:14px;">
            <div style="display:inline-flex; align-items:center; justify-content:center; padding:10px; border-radius:28px; background:rgba(255,255,255,0.18); border:2px solid rgba(255,255,255,0.42); box-shadow:0 12px 28px rgba(20, 22, 46, 0.28); backdrop-filter:blur(8px);">
                <img src="{logo_uri}" alt="Echolens Logo" style="height:82px; display:block;" />
            </div>
            <h1 style="text-align:center; color:#FFFFFF !important; margin-top:16px !important; letter-spacing:0.6px; text-shadow: 0 5px 0 #14162E, 0 12px 26px rgba(20, 22, 46, 0.35);">Echolens</h1>
            <div style="margin-top:10px; padding:6px 16px; border-radius:999px; background:rgba(255,255,255,0.18); border:1.5px solid rgba(255,255,255,0.38); color:#FFFFFF !important; font-family:'Outfit', sans-serif; font-size:0.95rem; font-weight:600; letter-spacing:0.2px;">
                ✨ AI Face &amp; Voice Attendance
            </div>
        </div>
    """, unsafe_allow_html=True)


def header_dashboard():
    logo_uri = _get_logo_data_uri()

    st.markdown(f"""
        <div style="display:flex; align-items:center; justify-content:flex-start; margin-bottom:8px;">
            <div style="display:inline-flex; align-items:center; gap:12px; padding:9px 20px; border-radius:18px; background:linear-gradient(135deg, #5865F2 0%, #7C3AED 100%); border:2.5px solid #14162E; box-shadow: 4px 4px 0px #14162E;">
                <img src="{logo_uri}" alt="Echolens Logo" style="height:40px; display:block;" />
                <span style="font-family:'Climate Crisis', sans-serif; font-size:1.55rem; color:#FFFFFF !important; letter-spacing:0.4px; line-height:1;">Echolens</span>
            </div>
        </div>
    """, unsafe_allow_html=True)
