import streamlit as st
import cv2
import numpy as np
from PIL import Image

# 1. Set up the web page title and description
st.set_page_config(page_title="Pencil Sketch Maker", page_icon="✏️", layout="centered")

st.title("✏️ Photo to Pencil Sketch Converter")
st.write("Upload any image, and this app will instantly turn it into a beautiful pencil sketch!")

# 2. Web File Uploader (Replaces tkinter's filedialog)
uploaded_file = st.file_uploader("Choose an image file...", type=["png", "jpg", "jpeg", "webp", "bmp"])

if uploaded_file is not None:
    # 3. Read the uploaded image using PIL and convert for OpenCV
    image = Image.open(uploaded_file)
    img_array = np.array(image)
    
    # OpenCV uses BGR, so if the image is RGB, we convert it
    if len(img_array.shape) == 3 and img_array.shape[2] == 3:
        img = cv2.cvtColor(img_array, cv2.COLOR_RGB2BGR)
    else:
        img = img_array

    # Create a nice layout with two columns to show Before and After side-by-side
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Original Image")
        st.image(image, use_container_width=True)

    # 4. Apply your exact core image processing logic
    with st.spinner("⏳ Converting your image to a sketch... Please wait."):
        try:
            # Convert to Grayscale
            gray_img = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
            
            # Invert the image
            inverted_img = 255 - gray_img
            
            # Apply a Gaussian Blur
            blurred_img = cv2.GaussianBlur(inverted_img, (21, 21), 0)
            
            # Blend to create the sketch effect
            inverted_blurred = 255 - blurred_img
            sketch = cv2.divide(gray_img, inverted_blurred, scale=256.0)
            
            # 5. Display the converted sketch in the second column
            with col2:
                st.subheader("Pencil Sketch")
                st.image(sketch, use_container_width=True)
            
            # 6. Add a Web Download Button so the user can save it to their PC
            # Convert OpenCV sketch back to a format Streamlit can let users download
            _, encoded_img = cv2.imencode('.png', sketch)
            byte_data = encoded_img.tobytes()
            
            st.success("🎉 Success! Your pencil sketch is ready.")
            st.download_button(
                label="📥 Download Pencil Sketch",
                data=byte_data,
                file_name="pencil_sketch.png",
                mime="image/png"
            )
            
        except Exception as e:
            st.error(f"An error occurred during processing: {e}")