import streamlit as st
import cv2
import numpy as np
from PIL import Image
from img_face_detection import detect_faces
import time

# Streamlit App
st.set_page_config(page_title="Face Detection App", page_icon="👤", layout="wide")

st.title("👤 Face Detection Application")

# Sidebar for mode selection
st.sidebar.header("Mode Selection")
mode = st.sidebar.radio("Choose Detection Mode:", ["📷 Image Upload", "📹 Live Webcam"])

# Sidebar for parameters
st.sidebar.header("Detection Parameters")
scale_factor = st.sidebar.slider("Scale Factor", 1.1, 2.0, 1.2, 0.05, 
                                  help="Smaller values = more thorough detection but slower")
min_neighbors = st.sidebar.slider("Min Neighbors", 1, 15, 6, 
                                   help="Higher values = fewer false positives")
min_size = st.sidebar.slider("Minimum Face Size", 20, 200, 40, 10,
                              help="Minimum size of detected faces in pixels")
use_equalization = st.sidebar.checkbox("Histogram Equalization", value=True,
                                        help="Improves detection in varying lighting conditions")
show_label = st.sidebar.checkbox("Show 'Face' Label", value=True,
                                   help="Display 'Face' text above detected faces")

if mode == "📷 Image Upload":
    st.write("Upload an image to detect faces using OpenCV's Haar Cascade Classifier")
    
    # File uploader
    uploaded_file = st.file_uploader("Choose an image...", type=["jpg", "jpeg", "png", "webp"])

    if uploaded_file is not None:
        # Load and display original image
        image = Image.open(uploaded_file)
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader("Original Image")
            st.image(image, use_container_width=True)
        
        # Convert PIL to numpy array (RGB)
        img_array = np.array(image)
        
        # Convert RGB to BGR for OpenCV
        img_bgr = cv2.cvtColor(img_array, cv2.COLOR_RGB2BGR)
        
        # Apply histogram equalization if enabled
        if use_equalization:
            gray = cv2.cvtColor(img_bgr, cv2.COLOR_BGR2GRAY)
            gray = cv2.equalizeHist(gray)
        else:
            gray = cv2.cvtColor(img_bgr, cv2.COLOR_BGR2GRAY)
        
        # Detect faces
        face_classifier = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
        faces = face_classifier.detectMultiScale(
            gray,
            scaleFactor=scale_factor,
            minNeighbors=min_neighbors,
            minSize=(min_size, min_size),
            flags=cv2.CASCADE_SCALE_IMAGE
        )
        
        # Draw rectangles and labels
        for (x, y, w, h) in faces:
            cv2.rectangle(img_bgr, (x, y), (x+w, y+h), (0, 255, 0), 4)
            if show_label:
                cv2.putText(img_bgr, 'Face', (x, y-10), cv2.FONT_HERSHEY_SIMPLEX, 0.9, (0, 255, 0), 2)
        
        # Convert back to RGB for display
        result_img = cv2.cvtColor(img_bgr, cv2.COLOR_BGR2RGB)
        
        with col2:
            st.subheader("Detected Faces")
            st.image(result_img, use_container_width=True)
        
        # Display results
        st.success(f"✅ Detected {len(faces)} face(s) in the image!")

    else:
        st.info("👆 Please upload an image to get started")

else:  # Live Webcam Mode
    st.write("Connect to a live webcam stream for real-time face detection")
    
    # URL input
    webcam_url = st.text_input("Webcam URL (IP Webcam)", 
                                value="http://YOUR_PHONE_IP:8080/video",
                                help="Enter the URL from your IP Webcam app")
    
    # Camera source selection
    use_ip_cam = st.checkbox("Use IP Webcam", value=True)
    
    if not use_ip_cam:
        camera_index = st.number_input("Or use local camera index", min_value=0, max_value=5, value=0)
    
    # Control buttons
    col1, col2 = st.columns(2)
    with col1:
        start_button = st.button("🎥 Start Detection", type="primary")
    with col2:
        stop_button = st.button("⏹️ Stop Detection")
    
    # Placeholders
    frame_placeholder = st.empty()
    status_placeholder = st.empty()
    
    if start_button:
        # Open camera
        if use_ip_cam:
            cap = cv2.VideoCapture(webcam_url)
        else:
            cap = cv2.VideoCapture(camera_index)
        
        if not cap.isOpened():
            st.error("❌ Unable to connect to camera! Check your URL or camera index.")
        else:
            status_placeholder.success("✅ Connected to camera!")
            face_classifier = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
            
            # Session state for stop control
            if 'stop_webcam' not in st.session_state:
                st.session_state.stop_webcam = False
            
            frame_count = 0
            while not st.session_state.stop_webcam:
                ret, frame = cap.read()
                if not ret:
                    st.error("Failed to read frame from camera")
                    break
                
                # Convert to grayscale
                gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
                
                # Apply histogram equalization if enabled
                if use_equalization:
                    gray = cv2.equalizeHist(gray)
                
                # Detect faces
                faces = face_classifier.detectMultiScale(
                    gray,
                    scaleFactor=scale_factor,
                    minNeighbors=min_neighbors,
                    minSize=(min_size, min_size),
                    flags=cv2.CASCADE_SCALE_IMAGE
                )
                
                # Draw rectangles and labels
                for (x, y, w, h) in faces:
                    cv2.rectangle(frame, (x, y), (x+w, y+h), (0, 255, 0), 4)
                    if show_label:
                        cv2.putText(frame, 'Face', (x, y-10), cv2.FONT_HERSHEY_SIMPLEX, 0.9, (0, 255, 0), 2)
                
                # Convert BGR to RGB for display
                frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
                
                # Display frame
                frame_placeholder.image(frame_rgb, channels="RGB", use_container_width=True)
                status_placeholder.info(f"👤 Detected {len(faces)} face(s) | Frame: {frame_count}")
                
                frame_count += 1
                time.sleep(0.03)  # ~30 FPS
                
                # Check if stop button was pressed
                if stop_button:
                    st.session_state.stop_webcam = True
                    break
            
            cap.release()
            status_placeholder.warning("⏹️ Camera stopped")
    
    if stop_button:
        st.session_state.stop_webcam = True
        st.warning("⏹️ Stopping camera...")
    
# Footer
st.markdown("---")
st.markdown("Built with Streamlit and OpenCV | Haar Cascade Classifier for Face Detection")
