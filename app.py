import streamlit as st
import google.generativeai as genai
import os
from dotenv import load_dotenv
import base64
import io

# --- Configuration ---
load_dotenv()
try:
    api_key = os.getenv("GOOGLE_API_KEY")
    if not api_key:
        raise ValueError("GOOGLE_API_KEY environment variable is not set.")
    genai.configure(api_key=api_key)
except ValueError as e:
    st.error(f"Configuration Error: {e}")
    st.info("Please set up your GOOGLE_API_KEY in a .env file.")
    st.stop()

# --- Gemini Model Initialization ---
# We'll use gemini-1.5-flash which supports multi-modal input (text and images)
model = genai.GenerativeModel('gemini-1.5-flash')

# --- Helper function to convert image to base64 for the API call ---
def get_image_as_base64(uploaded_file):
    """Converts a Streamlit uploaded file to a base64 encoded string."""
    bytes_data = uploaded_file.getvalue()
    return base64.b64encode(bytes_data).decode("utf-8")

# --- Streamlit UI ---
st.set_page_config(page_title="Nutritionist Gen AI 🥑", layout="centered")
st.title("Nutritionist Gen AI 🤖")
st.markdown("### Get nutritional information about any food item.")

# Input from the user - now handles both text and images
st.markdown("You can either enter a food item or upload an image.")
food_item_text = st.text_input("Enter a food item:", placeholder="e.g., Avocado, Grilled Salmon, Banana")
uploaded_image = st.file_uploader("Or, upload an image of food:", type=["jpg", "jpeg", "png"])

# --- Action Buttons ---
st.divider()
col1, col2 = st.columns(2)
with col1:
    summary_button = st.button("Is this meal healthy?")
with col2:
    numerical_button = st.button("Get Nutritional breakdown")

if summary_button or numerical_button:
    if not food_item_text and not uploaded_image:
        st.warning("Please enter a food item or upload an image to get started!")
    else:
        with st.spinner("Analyzing your food item..."):
            try:
                prompt_parts = []
                
                # Check for image or text input
                if uploaded_image:
                    image_base64 = get_image_as_base64(uploaded_image)
                    prompt_parts.append({
                        "inline_data": {
                            "mime_type": uploaded_image.type,
                            "data": image_base64
                        }
                    })

                if summary_button:
                    # Prompt for health summary and verdict
                    text_prompt = "Analyze the provided food. Tell me if it is a healthy and balanced meal according to general nutritional guidelines. Explain your reasoning and provide a brief, descriptive summary of the food."
                    if food_item_text:
                        text_prompt += f"\n\nThe food item is: {food_item_text}"
                    prompt_parts.insert(0, text_prompt)

                elif numerical_button:
                    # Prompt for numerical breakdown
                    text_prompt = "Analyze the provided food. Provide a detailed numerical nutritional breakdown, including calories, macronutrients (Carbohydrates, Protein, Fat), and key vitamins/minerals. Finally, provide a summary of the total estimated nutritional content."
                    if food_item_text:
                        text_prompt += f"\n\nThe food item is: {food_item_text}"
                    prompt_parts.insert(0, text_prompt)
                
                # Send the prompt to the model
                response = model.generate_content(prompt_parts)
                
                # Display the model's response
                st.subheader("Analysis Results")
                st.write(response.text)
                
            except Exception as e:
                st.error(f"An error occurred: {e}")
