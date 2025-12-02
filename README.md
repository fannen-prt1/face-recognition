# 👤 Face Detection Application

A real-time face detection application using OpenCV's Haar Cascade Classifier with both static image analysis and live webcam streaming capabilities.

## 📋 Features

- **📷 Image Upload Mode**: Upload and analyze static images (JPG, PNG, WebP)
- **📹 Live Webcam Mode**: Real-time face detection from IP webcam or local camera
- **⚙️ Adjustable Parameters**: Fine-tune detection sensitivity with customizable parameters
- **🎨 Visual Enhancements**: Histogram equalization for better detection in varying lighting
- **🏷️ Face Labels**: Optional labeling of detected faces
- **🌐 Web Interface**: User-friendly Streamlit interface

## 🚀 Getting Started

### Prerequisites

- Python 3.7 or higher
- A webcam or IP Webcam app on your phone (optional for live mode)

### Installation

1. **Clone the repository**
```bash
git clone https://github.com/fannen-prt1/simple_face_detection.git
cd simple_face_detection
```

2. **Create a virtual environment**
```bash
python -m venv venv
```

3. **Activate the virtual environment**
- Windows (PowerShell):
  ```bash
  .\venv\Scripts\Activate.ps1
  ```
- Linux/Mac:
  ```bash
  source venv/bin/activate
  ```

4. **Install dependencies**
```bash
pip install -r requirements.txt
```

## 📱 Usage

### Streamlit Web App (Recommended)

Run the interactive web application:
```bash
streamlit run main.py
```

Then open your browser to the URL shown (usually `http://localhost:8501`)

**Features:**
- Choose between Image Upload or Live Webcam mode
- Adjust detection parameters in real-time
- Toggle histogram equalization and face labels
- For live webcam: Enter your IP webcam URL or use local camera

### Command Line Scripts

**Image Face Detection:**
```bash
python img_face_detection.py
```
Make sure to update `image_path` in the file with your own image location (provide your own test images).

**Live Webcam Detection:**
```bash
python real_time_face_detection.py
```
Update the `url` variable with your IP webcam address before running.

### Setting Up IP Webcam

1. Install "IP Webcam" app on your Android phone (or similar app for iOS)
2. Open the app and start the server
3. Note the URL displayed (e.g., `http://192.168.1.100:8080`)
4. Make sure your phone and computer are on the same WiFi network
5. Use the URL with `/video` suffix: `http://YOUR_PHONE_IP:8080/video`

## 📁 Project Structure

```
simple_face_detection/
│
├── main.py                          # Streamlit web application
├── real_time_face_detection.py      # Live webcam detection script
├── img_face_detection.py            # Image detection script with reusable functions
├── webp_to_jpg.py                   # WebP to JPG converter utility
├── requirements.txt                 # Python dependencies
└── README.md                        # This file
```

## ⚙️ Configuration

### Detection Parameters

- **Scale Factor** (1.1 - 2.0): Controls image pyramid scaling. Lower values = more thorough but slower
- **Min Neighbors** (1 - 15): Minimum neighbors for detection. Higher values = fewer false positives
- **Min Size** (20 - 200): Minimum face size in pixels to detect
- **Histogram Equalization**: Improves detection in varying lighting conditions
- **Show Labels**: Display "Face" text above detected faces

### Recommended Settings

For best results:
- **Indoor/Good Lighting**: scaleFactor=1.3, minNeighbors=6-8
- **Outdoor/Variable Lighting**: scaleFactor=1.2, minNeighbors=4-6, enable histogram equalization
- **Multiple Faces**: Lower minNeighbors (4-5)
- **Reduce False Positives**: Higher minNeighbors (8-10)

## 🛠️ Technologies Used

- **OpenCV**: Computer vision and face detection
- **Streamlit**: Web application framework
- **NumPy**: Numerical operations
- **Pillow**: Image processing
- **Matplotlib**: Image visualization
- **Pandas**: Data handling

## 📝 How It Works

The application uses OpenCV's Haar Cascade Classifier for face detection:

1. **Image Preprocessing**: Converts images to grayscale and optionally applies histogram equalization
2. **Face Detection**: Uses `haarcascade_frontalface_default.xml` to detect faces
3. **Post-processing**: Draws rectangles and labels around detected faces
4. **Display**: Shows results in web interface or window

## 🤝 Contributing

Contributions are welcome! Feel free to:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📄 License

This project is open source and available under the MIT License.

## 🙏 Acknowledgments

- OpenCV team for the Haar Cascade classifiers
- Streamlit for the excellent web framework
- Community contributors and users

## 📧 Contact

For questions or suggestions, please open an issue on GitHub.

---

**Note**: This application is for educational and demonstration purposes. For production use, consider using more advanced face detection models like MTCNN, Dlib, or deep learning-based approaches.
