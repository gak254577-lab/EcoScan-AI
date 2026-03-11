import streamlit as st
from PIL import Image
from google import genai

# Use your valid API Key
client = genai.Client(api_key="AIzaSyAdMdgNSd3IJCs6Wo9bVBcQXisPWRSx6jg") 

st.title("♻️ AI Waste Classifier")

uploaded_file = st.file_uploader("Upload waste image", type=["jpg","png","jpeg"])

if uploaded_file:
    image = Image.open(uploaded_file)
    st.image(image, caption="Uploaded Image")

    prompt = """
    Identify the waste material in this image.
    Suggest 3 DIY reuse ideas.
    Suggest recycling methods specifically for Ghaziabad, India.
    """

    if st.button("Classify Waste"):
        # Changed model to gemini-2.5-flash (Current 2026 Stable)
        response = client.models.generate_content(
            model="gemini-2.5-flash", 
            contents=[prompt, image]
        )
        
        st.subheader("Results")
        st.write(response.text)