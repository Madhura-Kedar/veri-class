
import streamlit as st


def style_background_home():

    st.markdown("""
        <style>

            .stApp {
                background: #172554 !important;
            }

            .stApp div[data-testid="stColumn"] {
                background-color: #DCEBFF !important;
                padding: 2.5rem !important;
                border-radius: 3rem !important;
            }

            .stApp h1 {
                color: white !important;
            }

            .stApp div[data-testid="stColumn"] h1,
            .stApp div[data-testid="stColumn"] h2,
            .stApp div[data-testid="stColumn"] h3 {
                color: #172554 !important;
            }

        </style>
    """, unsafe_allow_html=True)


def style_background_dashboard():

    st.markdown("""
        <style>

            .stApp {
                background: #F4F7FF !important;
            }
            .stApp h1,
            .stApp h2,
            .stApp h3 ,
            .stApp h4{
                color: #172554 !important;
                -webkit-text-fill-color: #172554 !important;
            }
            /* Input labels and widget labels */
            .stApp [data-testid="stWidgetLabel"],
            .stApp [data-testid="stWidgetLabel"] p,
            .stApp label {
                color: #172554 !important;
                -webkit-text-fill-color: #172554 !important;
                opacity: 1 !important;
            }

            /* Normal text and markdown */
            .stApp [data-testid="stMarkdownContainer"],
            .stApp [data-testid="stMarkdownContainer"] p,
            .stApp [data-testid="stMarkdownContainer"] span {
                color: #172554 !important;
                -webkit-text-fill-color: #172554 !important;
                opacity: 1 !important;
            }

            /* Captions and instructions */
            .stApp [data-testid="stCaptionContainer"],
            .stApp [data-testid="stCaptionContainer"] p {
                color: #334155 !important;
                -webkit-text-fill-color: #334155 !important;
                opacity: 1 !important;
            }

        </style>
    """, unsafe_allow_html=True)



def style_base_layout():

    st.markdown("""
        <style>

            /* Google Fonts - KEEP THESE FIRST */

            @import url('https://fonts.googleapis.com/css2?family=Climate+Crisis:YEAR@1979&display=swap');
            @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@100..900&display=swap');


            /* Hide Streamlit Header */

            header[data-testid="stHeader"] {
                display: none !important;
            }

            [data-testid="stToolbar"] {
                display: none !important;
            }

            [data-testid="stStatusWidget"] {
                display: none !important;
            }

            [data-testid="stDecoration"] {
                display: none !important;
            }

            footer {
                visibility: hidden !important;
            }

            /* Remove Extra Top Spacing */

            .block-container {
                padding-top: 0rem !important;
            }


            /* Headings */

            h1 {
                font-family: 'Climate Crisis', sans-serif !important;
                font-size: 3.5rem !important;
                line-height: 1.1 !important;
                margin-bottom: 0rem !important;
            }

            h2 {
                font-family: 'Climate Crisis', sans-serif !important;
                font-size: 2rem !important;
                line-height: 0.9 !important;
                margin-bottom: 0rem !important;
            }

            h3, h4, p, label {
                font-family: 'Outfit', sans-serif !important;
            }


            /* Primary Buttons - Blue */

            button {
                border-radius: 1.5rem !important;
                background-color: #4169E1 !important;
                color: white !important;
                padding: 10px 20px !important;
                border: none !important;
                transition: transform 0.25s ease-in-out !important;
            }


            /* Secondary Buttons - Yellow */

            button[kind="secondary"] {
                border-radius: 1.5rem !important;
                background-color: #FACC15 !important;
                color: #172554 !important;
                padding: 10px 20px !important;
                border: none !important;
                transition: transform 0.25s ease-in-out !important;
            }


            /* Tertiary Buttons - Navy */

            button[kind="tertiary"] {
            border-radius: 1.5rem !important;
            background-color: #172554 !important;
            color: white !important;
            padding: 10px 20px !important;
            border: none !important;
            transition: transform 0.25s ease-in-out !important;
            }

            /* Fix Tertiary Button Text Visibility */

            .stApp button[kind="tertiary"] [data-testid="stMarkdownContainer"],
            .stApp button[kind="tertiary"] [data-testid="stMarkdownContainer"] p,
            .stApp button[kind="tertiary"] [data-testid="stMarkdownContainer"] span {
                color: #FFFFFF !important;
                -webkit-text-fill-color: #FFFFFF !important;
                opacity: 1 !important;
            }


            /* Hover Effect */

            button:hover {
                transform: scale(1.05);
            }

        </style>
    """, unsafe_allow_html=True)
