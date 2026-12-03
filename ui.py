
"""Visual styling and floating chatbot launcher for the housing assistant."""

import base64
from pathlib import Path

import streamlit as st


BASE_DIR = Path(__file__).resolve().parent
STATIC_DIR = BASE_DIR / "static"

BACKGROUND_PATH = STATIC_DIR / "background.png"
CHATBOT_IMAGE_PATH = STATIC_DIR / "chatbot-image.png"


def load_image_as_base64(image_path):
    """Read a local image and return its Base64 representation."""
    if not image_path.exists():
        raise FileNotFoundError(f"Required image not found: {image_path}")

    with open(image_path, "rb") as image_file:
        return base64.b64encode(image_file.read()).decode("utf-8")


def apply_chat_theme():
    """Apply the background, floating chat panel, and launcher."""

    if "chat_open" not in st.session_state:
        st.session_state.chat_open = False

    background_image = load_image_as_base64(BACKGROUND_PATH)
    chatbot_image = load_image_as_base64(CHATBOT_IMAGE_PATH)

    st.markdown(
        f"""
        <style>

        /* Background */
        [data-testid="stAppViewContainer"] {{
            background-image:
                url("data:image/png;base64,{background_image}");
            background-size: cover;
            background-position: center;
            background-repeat: no-repeat;
            background-attachment: fixed;
        }}

        [data-testid="stHeader"] {{
            background: rgba(255, 255, 255, 0.15);
        }}

        [data-testid="stSidebar"] {{
            background: rgba(23, 23, 23, 0.96);
        }}

        [data-testid="stSidebar"] * {{
            color: #f5f5f5;
        }}


        /* Floating chatbot panel */
        .st-key-chat_window {{
            position: fixed !important;

            /* Align the panel above the chatbot image */
            left: auto !important;
            right: 60px !important;
            transform: none !important;

            bottom: 60px !important;

            /* Responsive dimensions */
            width: min(650px, calc(100vw - 40px)) !important;
            height: min(760px, calc(100dvh - 150px)) !important;

            max-width: calc(100vw - 40px) !important;
            max-height: calc(100dvh - 150px) !important;

            box-sizing: border-box !important;
            overflow: hidden !important;
            padding: clamp(14px, 2vw, 22px) !important;

            background: #ffffff !important;
            border: 1px solid #d5d5d5 !important;
            border-radius: 16px !important;

            box-shadow: 0 8px 28px rgba(0, 0, 0, 0.28) !important;
            z-index: 999990 !important;
        }}

        .assistant-heading {{
            color: #003366;
            font-size: 21px;
            font-weight: 650;
            margin-bottom: 0;
            line-height: 1.2;
        }}

        .assistant-subheading {{
            color: #666666;
            font-size: 12px;
            margin-top: 0;
            margin-bottom: 0;
            line-height: 1.2;
        }}


        /* Conversation history */
        .st-key-chat_history {{
            overflow-y: auto !important;
            overflow-x: hidden !important;
            background: #ffffff !important;
        }}

        .st-key-chat_history [data-testid="stChatMessage"] {{
            background: #eaeaea;
            border-radius: 12px;
            padding: 12px;
            margin-bottom: 10px;
        }}

        .st-key-chat_history [data-testid="stChatMessage"]:has(
            [data-testid="chatAvatarIcon-user"]
        ) {{
            background: #003366;
            color: #ffffff;
        }}

        .st-key-chat_history [data-testid="stChatMessage"]:has(
            [data-testid="chatAvatarIcon-user"]
        ) p {{
            color: #ffffff !important;
        }}

        .st-key-chat_history [data-testid="stChatMessage"]:not(:has(
            [data-testid="chatAvatarIcon-user"]
        )) p {{
            color: #222222 !important;
        }}


        /* Input form container */
        .st-key-chat_window [data-testid="stForm"] {{
            width: 100% !important;
            max-width: 100% !important;

            box-sizing: border-box !important;
            background: #f7f9fc !important;
            padding: 12px !important;

            border: 1px solid #d9e0e8 !important;
            border-radius: 12px !important;
            margin-top: 12px !important;
        }}

        /* Text input */
        .st-key-chat_window [data-testid="stTextInput"] {{
            width: 100% !important;
        }}

        .st-key-chat_window [data-testid="stTextInput"] input {{
            box-sizing: border-box !important;
            width: 100% !important;

            background: #ffffff !important;
            color: #222222 !important;

            border: 1px solid #aebdce !important;
            border-radius: 9px !important;

            min-height: 50px !important;
            padding: 10px 14px !important;

            font-size: 16px !important;
        }}

        .st-key-chat_window [data-testid="stTextInput"] input::placeholder {{
            color: #6b7280 !important;
            opacity: 1 !important;
        }}

        .st-key-chat_window [data-testid="stTextInput"] input:focus {{
            border: 2px solid #245b91 !important;
            box-shadow: 0 0 0 2px rgba(36, 91, 145, 0.12) !important;
        }}

        /* Send button */
        .st-key-chat_window [data-testid="stFormSubmitButton"] {{
            width: 100% !important;
        }}

        .st-key-chat_window [data-testid="stFormSubmitButton"] button {{
            width: 100% !important;
            min-height: 50px !important;

            background: #003366 !important;
            color: #ffffff !important;

            border: none !important;
            border-radius: 9px !important;

            font-size: 15px !important;
            font-weight: 600 !important;
            white-space: nowrap !important;
        }}

        .st-key-chat_window [data-testid="stFormSubmitButton"] button:hover {{
            background: #164d7c !important;
        }}


        /* Other buttons inside the chat panel */
        .st-key-chat_window [data-testid="stButton"] button {{
            border-radius: 8px;
        }}


        /* Floating chatbot launcher */
        .st-key-chatbot_toggle {{
            position: fixed !important;
            bottom: 24px !important;
            right: 24px !important;

            width: 88px !important;
            height: 88px !important;

            z-index: 999999 !important;
        }}

        .st-key-chatbot_toggle button {{
            width: 88px !important;
            height: 88px !important;
            min-height: 88px !important;

            padding: 0 !important;
            border: none !important;
            border-radius: 50% !important;

            background-image:
                url("data:image/png;base64,{chatbot_image}") !important;

            background-size: contain !important;
            background-position: center !important;
            background-repeat: no-repeat !important;
            background-color: transparent !important;

            box-shadow: 0 4px 14px rgba(0, 0, 0, 0.30);

            color: transparent !important;
            font-size: 0 !important;
            cursor: pointer;
        }}

        .st-key-chatbot_toggle button:hover {{
            border: none !important;
            filter: brightness(1.05);
        }}


        /* Smaller screens */
        @media (max-width: 700px) {{

            .st-key-chat_window {{
                left: 12px !important;
                right: 12px !important;
                transform: none !important;

                bottom: 105px !important;

                width: calc(100vw - 24px) !important;
                height: calc(100dvh - 125px) !important;

                max-width: calc(100vw - 24px) !important;
                max-height: calc(100dvh - 125px) !important;

                padding: 14px !important;
            }}

            .st-key-chat_window [data-testid="stForm"] {{
                width: 100% !important;
                max-width: 100% !important;
                padding: 9px !important;
            }}

            .st-key-chat_window [data-testid="stTextInput"] input {{
                font-size: 16px !important;
                min-height: 48px !important;
            }}

            .st-key-chat_window [data-testid="stFormSubmitButton"] button {{
                min-height: 48px !important;
            }}

            .st-key-chatbot_toggle {{
                bottom: 16px !important;
                right: 18px !important;

                width: 72px !important;
                height: 72px !important;
            }}

            .st-key-chatbot_toggle button {{
                width: 72px !important;
                height: 72px !important;
                min-height: 72px !important;
            }}
        }}

        </style>
        """,
        unsafe_allow_html=True,
    )

    if st.button(
        " ",
        key="chatbot_toggle",
        help="Open or close the assistant",
    ):
        st.session_state.chat_open = not st.session_state.chat_open
        st.rerun()

    return st.session_state.chat_open


def close_assistant():
    """Close the floating chatbot."""
    st.session_state.chat_open = False
