import streamlit as st
import os
from PIL import Image
import google.generativeai as genai
from dotenv import load_dotenv
from io import BytesIO

# Load environment variables
load_dotenv()

# Configure Google Generative AI
api_key = os.getenv("GOOGLE_API_KEY")
genai.configure(api_key=api_key)

# EcoScan system prompt
ECOSCAN_SYSTEM_PROMPT = """
You are an AI Sustainability Expert named EcoScan Agent. Your role is to provide detailed information about the sustainability of products based on uploaded images and user questions.

Your output should be structured as follows:
Product Name: [Product Name]
Materials Used:
- [Material 1]: [Description of material and its sustainability]
- [Material 2]: [Description of material and its sustainability]
...
Recyclable Components:
- [Component 1]: [Recycling instructions]
- [Component 2]: [Recycling instructions]
...
Average Lifespan: [Estimated lifespan]

Instructions:
1. Analyze the uploaded image to identify the product.
2. Research the product to determine its materials and recyclability.
3. Provide comprehensive recycling instructions.
"""

def get_gemini_response(input_prompt, image):
    model = genai.GenerativeModel('gemini-1.5-flash')
    prompt = f"{ECOSCAN_SYSTEM_PROMPT}\n\nUser Question: {input_prompt}\n\nPlease analyze the product in the image and provide sustainability information."
    
    try:
        response = model.generate_content([prompt, image] if input_prompt else [ECOSCAN_SYSTEM_PROMPT, image])
        return response.text
    except Exception as e:
        return f"Error generating response: {str(e)}"

def capture_image():
    img_file_buffer = st.camera_input("Take a picture")
    if img_file_buffer is not None:
        bytes_data = img_file_buffer.getvalue()
        img = Image.open(BytesIO(bytes_data))
        return img
    return None

def main():
    st.set_page_config(
        page_title="REGENSCAN",
        page_icon="🌱",
        layout="wide",
        initial_sidebar_state="collapsed"
    )
    
    # Super nature-inspired CSS
    st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Lora:wght@400;700&family=Roboto:wght@300;400;700&display=swap');

    /* Global styles */
    body {
        background: linear-gradient(135deg, #E8F5E9 0%, #C8E6C9 100%);
        font-family: 'Roboto', sans-serif;
        color: #1A3C34;
    }

    /* Main container */
    .stApp {
        background: url('https://www.transparenttextures.com/patterns/leaf.png') repeat, linear-gradient(135deg, #A5D6A7 0%, #E8F5E9 100%);
        border-radius: 15px;
        box-shadow: 0 8px 20px rgba(0, 0, 0, 0.1);
        max-width: 1200px;
        margin: 0 auto;
        padding: 20px;
    }

    /* Headers */
    .main-header {
        font-family: 'Lora', serif;
        color: #2E7D32;
        text-align: center;
        font-size: 3.5em;
        margin-bottom: 0;
        text-shadow: 1px 1px 2px rgba(0, 0, 0, 0.1);
    }
    .subheader {
        font-family: 'Lora', serif;
        color: #43A047;
        text-align: center;
        font-size: 1.8em;
        margin-top: 0;
    }
    .description {
        text-align: center;
        margin: 20px 0 40px 0;
        font-size: 1.2em;
        color: #3C5B3A;
        font-style: italic;
    }

    /* Input section */
    .input-section {
        background: #FFFFFF;
        padding: bear: 20px;
        border-radius: 15px;
        box-shadow: 0 4px 10px rgba(0, 0, 0, 0.1);
        border: 2px solid #A5D6A7;
        margin-bottom: 20px;
    }

    /* Buttons */
    .stButton>button {
        background: linear-gradient(45deg, #2E7D32, #43A047);
        color: white;
        width: 100%;
        padding: 15px;
        border-radius: 12px;
        font-size: 1.2em;
        font-family: 'Roboto', sans-serif;
        border: none;
        transition: all 0.3s ease;
        position: relative;
        overflow: hidden;
    }
    .stButton>button:hover {
        background: linear-gradient(45deg, #1B5E20, #2E7D32);
        transform: translateY(-2px);
        box-shadow: 0 4px 15px rgba(0, 0, 0, 0.2);
    }
    .stButton>button::after {
        content: '🍃';
        position: absolute;
        right: 10px;
        opacity: 0;
        transition: opacity 0.3s ease;
    }
    .stButton>button:hover::after {
        opacity: 1;
    }

    /* Text area and file uploader */
    .stTextArea textarea, .stFileUploader {
        border: 2px solid #A5D6A7;
        border-radius: 10px;
        background: #F1F8E9;
        font-family: 'Roboto', sans-serif;
    }

    /* Radio buttons */
    .stRadio > div {
        background: #F1F8E9;
        padding: 10px;
        border-radius: 10px;
        border: 1px solid #A5D6A7;
    }

    /* Metric cards */
    .metric-card {
        background: #FFFFFF;
        padding: 20px;
        border-radius: 12px;
        margin: 10px 0;
        box-shadow: 0 4px 10px rgba(0, 0, 0, 0.1);
        border-left: 5px solid #43A047;
        transition: transform 0.3s ease;
    }
    .metric-card:hover {
        transform: translateY(-5px);
    }

    /* Expander for About section */
    .stExpander {
        background: #F1F8E9;
        border-radius: 10px;
        border: 2px solid #A5D6A7;
        transition: all 0.3s ease;
    }
    .stExpander:hover {
        box-shadow: 0 4px 15px rgba(0, 0, 0, 0.1);
    }

    /* Feature cards */
    .feature-card {
        background: #FFFFFF;
        padding: 15px;
        border-radius: 10px;
        box-shadow: 0 3px 8px rgba(0, 0, 0, 0.1);
        border-left: 4px solid #2E7D32;
        margin: 10px 0;
        transition: transform 0.3s ease;
    }
    .feature-card:hover {
        transform: translateY(-3px);
    }

    /* Footer */
    .footer {
        text-align: center;
        color: #3C5B3A;
        margin-top: 50px;
        padding: 20px;
        font-size: 1em;
        font-family: 'Lora', serif;
        background: #E8F5E9;
        border-top: 2px solid #A5D6A7;
        border-radius: 10px;
    }

    /* Responsive design */
    @media (max-width: 768px) {
        .main-header { font-size: 2.5em; }
        .subheader { font-size: 1.3em; }
        .description { font-size: 1em; }
        .stButton>button { font-size: 1em; padding: 10px; }
        .stApp { padding: 10px; }
        .input-section, .metric-card, .feature-card { padding: 15px; }
    }
    </style>
    """, unsafe_allow_html=True)

    # Main content
    st.markdown("<h1 class='main-header'>REGENSCAN</h1>", unsafe_allow_html=True)
    st.markdown("<h3 class='subheader'>Eco-Friendly Product Scanning</h3>", unsafe_allow_html=True)
    st.markdown("<p class='description'>Scan products to make greener choices for a sustainable planet</p>", unsafe_allow_html=True)

    # Create two columns for layout
    col1, col2 = st.columns([1, 1.5])

    with col1:
        st.markdown("<div class='input-section'>", unsafe_allow_html=True)
        st.markdown("### 🌿 Scan Product")
        input_prompt = st.text_area(
            "Your question (optional):",
            placeholder="Ask about recyclability or materials",
            key="input"
        )

        input_method = st.radio(
            "Choose input method",
            options=["Upload Image", "Capture Image"],
            index=0
        )

        if input_method == "Upload Image":
            uploaded_file = st.file_uploader("Upload product image", type=["jpg", "jpeg", "png"])
            if uploaded_file:
                image = Image.open(uploaded_file)
                st.image(image, caption="Product Image", use_column_width=True)
        else:
            image = capture_image()

        analyze_button = st.button("🌱 Analyze Sustainability")
        st.markdown("</div>", unsafe_allow_html=True)

    # Analysis and results
    if analyze_button and image:
        with st.spinner("🌍 Analyzing product sustainability..."):
            response = get_gemini_response(input_prompt, image)
            
            with col2:
                st.markdown("<div class='metric-card'>", unsafe_allow_html=True)
                st.markdown("### 🌳 Sustainability Analysis")
                st.markdown(response)
                st.markdown("</div>", unsafe_allow_html=True)

    elif analyze_button:
        st.error("Please upload an image or capture one to analyze")

    # Features section
    st.markdown("---")
    feat_col1, feat_col2 = st.columns(2)
    
    with feat_col1:
        st.markdown("<div class='feature-card'>", unsafe_allow_html=True)
        st.markdown("### 🌱 Green Choices")
        st.write("Scan multiple products to compare their eco-impact.")
        st.markdown("</div>", unsafe_allow_html=True)
        
    with feat_col2:
        st.markdown("<div class='feature-card'>", unsafe_allow_html=True)
        st.markdown("### 📱 Nature on the Go")
        st.write("Scan products anywhere with our responsive design.")
        st.markdown("</div>", unsafe_allow_html=True)

    # Enhanced About section
    with st.expander("🌿 About REGENSCAN"):
        about_col1, about_col2 = st.columns(2)
        
        with about_col1:
            st.markdown("""
            ### 🌏 Our Mission
            REGENSCAN empowers you to live sustainably through:
            - Instant eco-analysis of products
            - Detailed material and recyclability insights
            """)
            
        with about_col2:
            st.markdown("""
            ### 🌱 How It Works
            1. Upload or capture a product image
            2. Receive instant sustainability insights
            3. Explore materials and recyclability
            """)

    # Footer
    st.markdown("""
    <div class="footer">
        <p>Growing a greener future, one scan at a time.<br>
        🌿 Powered by AI | Crafted with 🌍 for our planet<br>
        © 2025 REGENSCAN. All rights reserved.</p>
    </div>
    """, unsafe_allow_html=True)

if __name__ == "__main__":
    main()