import streamlit as st


def style_background_home():
    st.markdown("""
        <style>
            .stApp {
                background:
                    radial-gradient(circle at 12% 14%, rgba(34, 211, 238, 0.42) 0%, transparent 38%),
                    radial-gradient(circle at 88% 18%, rgba(236, 72, 153, 0.38) 0%, transparent 40%),
                    radial-gradient(circle at 75% 88%, rgba(167, 139, 250, 0.45) 0%, transparent 42%),
                    linear-gradient(135deg, #4F46E5 0%, #5865F2 52%, #7C3AED 100%) !important;
            }

            .stApp div[data-testid="stColumn"] {
                background: #FFFFFF !important;
                padding: 2.25rem !important;
                border-radius: 2rem !important;
                border: 2.5px solid #14162E !important;
                box-shadow: 7px 7px 0px #14162E !important;
                transition: transform 0.2s ease, box-shadow 0.2s ease !important;
            }

            .stApp div[data-testid="stColumn"]:hover {
                transform: translate(-2px, -3px);
                box-shadow: 10px 10px 0px #14162E !important;
            }
        </style>
    """, unsafe_allow_html=True)


def style_background_dashboard():
    st.markdown("""
        <style>
            .stApp {
                background:
                    radial-gradient(circle at 8% 8%, rgba(199, 210, 254, 0.55) 0%, transparent 38%),
                    radial-gradient(circle at 92% 12%, rgba(251, 207, 232, 0.48) 0%, transparent 36%),
                    radial-gradient(circle at 85% 92%, rgba(165, 243, 252, 0.48) 0%, transparent 38%),
                    #F7F8FF !important;
            }

            .stApp h1, .stApp h2, .stApp h3, .stApp h4,
            .stApp label, .stApp [data-testid="stCaptionContainer"] {
                color: #14162E;
            }
        </style>
    """, unsafe_allow_html=True)


def style_base_layout():
    st.markdown("""
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Climate+Crisis:YEAR@1979&display=swap');
        @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@100..900&display=swap');

            :root, html, body, .stApp {
                color-scheme: light !important;
            }

            /* Hide Top Bar of streamlit */
            #MainMenu, footer, header {
                visibility: hidden;
            }

            .block-container {
                padding-top: 1.5rem !important;
            }

            h1 {
                font-family: 'Climate Crisis', sans-serif !important;
                font-size: 3.5rem !important;
                line-height: 1.1 !important;
                margin-bottom: 0rem !important;
            }

            h2 {
                font-family: 'Climate Crisis', sans-serif !important;
                font-size: 1.9rem !important;
                line-height: 1.1 !important;
                margin-bottom: 0.4rem !important;
                color: #14162E !important;
            }

            h3, h4, p, label, input, textarea, select {
                font-family: 'Outfit', sans-serif !important;
            }

            /* Neo-pop Light Mode Buttons */
            button[kind="primary"],
            .stButton > button:not([kind="secondary"]):not([kind="tertiary"]) {
                border-radius: 1rem !important;
                background: #5865F2 !important;
                color: #FFFFFF !important;
                padding: 10px 20px !important;
                border: 2px solid #14162E !important;
                box-shadow: 3px 3px 0px #14162E !important;
                font-weight: 600 !important;
                transition: transform 0.16s ease, box-shadow 0.16s ease, filter 0.16s ease !important;
            }

            button[kind="primary"] p,
            button[kind="primary"] span,
            .stButton > button:not([kind="secondary"]):not([kind="tertiary"]) p,
            .stButton > button:not([kind="secondary"]):not([kind="tertiary"]) span {
                color: #FFFFFF !important;
            }

            button[kind="secondary"] {
                border-radius: 1rem !important;
                background: #EC4899 !important;
                color: #FFFFFF !important;
                padding: 10px 20px !important;
                border: 2px solid #14162E !important;
                box-shadow: 3px 3px 0px #14162E !important;
                font-weight: 600 !important;
                transition: transform 0.16s ease, box-shadow 0.16s ease, filter 0.16s ease !important;
            }

            button[kind="secondary"] p,
            button[kind="secondary"] span {
                color: #FFFFFF !important;
            }

            button[kind="tertiary"] {
                border-radius: 1rem !important;
                background: #FFFFFF !important;
                color: #14162E !important;
                padding: 10px 20px !important;
                border: 2px solid #14162E !important;
                box-shadow: 3px 3px 0px #14162E !important;
                font-weight: 600 !important;
                transition: transform 0.16s ease, box-shadow 0.16s ease, background 0.16s ease !important;
            }

            button[kind="tertiary"] p,
            button[kind="tertiary"] span {
                color: #14162E !important;
            }

            button[kind="tertiary"]:hover {
                background: #EEF2FF !important;
            }

            .stButton > button:hover {
                transform: translate(-2px, -2px) !important;
                box-shadow: 5px 5px 0px #14162E !important;
            }

            .stButton > button:active {
                transform: translate(1px, 1px) !important;
                box-shadow: 2px 2px 0px #14162E !important;
            }

            /* Crisp Light Mode Inputs, Selectboxes & Containers */
            div[data-baseweb="input"] > div,
            div[data-baseweb="select"] > div {
                background-color: #FFFFFF !important;
                border: 2px solid #14162E !important;
                border-radius: 14px !important;
                color: #14162E !important;
                box-shadow: 2px 2px 0px rgba(20, 22, 46, 0.15) !important;
            }

            div[data-testid="stVerticalBlockBorderWrapper"] {
                background: #FFFFFF !important;
                border: 2px solid #14162E !important;
                border-radius: 20px !important;
                box-shadow: 5px 5px 0px #14162E !important;
                padding: 1rem !important;
            }

            div[data-testid="stDataFrame"] {
                border: 2px solid #14162E !important;
                border-radius: 16px !important;
                overflow: hidden !important;
                box-shadow: 4px 4px 0px #14162E !important;
            }

            hr {
                border-color: rgba(20, 22, 46, 0.14) !important;
            }
        </style>
    """, unsafe_allow_html=True)
