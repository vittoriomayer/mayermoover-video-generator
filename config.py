"""
Configuration file for MayerMoover Video Generator
"""

import os

# Paths
import os

# Support both local Windows and Replit deployment
if os.path.exists(r"C:\Users\vitto\Desktop\MAYERMOOVER\logo.png"):
    LOGO_PATH = r"C:\Users\vitto\Desktop\MAYERMOOVER\logo.png"
elif os.path.exists("logo.png"):
    LOGO_PATH = "logo.png"
else:
    LOGO_PATH = None  # Logo will be skipped if not found

OUTPUT_FOLDER = "output"
TEMP_FOLDER = "temp"
PRODUCT_IMAGES_FOLDER = "product_images"

# MayerMoover Website
MAYERMOOVER_URL = "https://www.mayermoover.com"

# Video Settings
VIDEO_WIDTH = 1920
VIDEO_HEIGHT = 1080
VIDEO_FPS = 24
AVATAR_INTRO_PERCENTAGE = 0.2  # 20% of video for avatar intro

# Logo Settings
LOGO_SIZE = (180, 180)
LOGO_POSITION = "top-right"

# API Keys (for production use)
# Uncomment and set your API keys when ready
# OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")
# ELEVENLABS_API_KEY = os.getenv("ELEVENLABS_API_KEY", "")
# GOOGLE_SEARCH_API_KEY = os.getenv("GOOGLE_SEARCH_API_KEY", "")
# DID_API_KEY = os.getenv("DID_API_KEY", "")

# Speech Settings
SPEECH_VOICE = "alloy"  # OpenAI TTS voice
SPEECH_SPEED = 1.0

# Avatar Settings
AVATAR_STYLE = "professional"
AVATAR_UNIFORM = "business suit with company logo"

# Industrial Background Settings
BACKGROUND_STYLE = "industrial"
PRODUCT_INFO_PANEL_WIDTH_PERCENTAGE = 0.5
