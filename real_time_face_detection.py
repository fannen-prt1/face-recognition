import cv2

url = "http://YOUR_PHONE_IP:8080/video"  # Replace YOUR_PHONE_IP with your phone's IP address
cap = cv2.VideoCapture(url)

# Check if camera opened successfully
if not cap.isOpened():
    print("Erreur: Impossible de se connecter à la caméra!")
    print(f"Vérifiez que l'URL est correcte: {url}")
    print("Assurez-vous que:")
    print("1. L'application IP Webcam est lancée sur votre téléphone")
    print("2. Les deux appareils sont sur le même réseau WiFi")
    print("3. L'adresse IP affichée dans l'app correspond à l'URL")
    exit()

print("Connexion réussie à la caméra!")

face_classifier = cv2.CascadeClassifier(
    cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
)
def detect_bounding_box(vid):
    # Convert to grayscale
    gray = cv2.cvtColor(vid, cv2.COLOR_BGR2GRAY)
    
    # Apply histogram equalization for better contrast
    gray = cv2.equalizeHist(gray)
    
    # Detect faces with optimized parameters:
    # - scaleFactor: 1.2 (smaller = more thorough detection)
    # - minNeighbors: 6 (balanced - reduces false positives)
    # - minSize: (40,40) (can detect smaller faces)
    faces = face_classifier.detectMultiScale(
        gray,
        scaleFactor=1.2,
        minNeighbors=6,
        minSize=(40, 40),
        flags=cv2.CASCADE_SCALE_IMAGE
    )
    
    # Draw rectangles around detected faces
    for (x, y, w, h) in faces:
        cv2.rectangle(vid, (x, y), (x+w, y+h), (0, 255, 0), 4)
        # Optional: Add a label
        cv2.putText(vid, 'Face', (x, y-10), cv2.FONT_HERSHEY_SIMPLEX, 0.9, (0, 255, 0), 2)
    
    return faces

while True:
    ret, frame = cap.read()
    if not ret:
        break
    faces = detect_bounding_box(frame)
    cv2.imshow("Face", frame)


    if cv2.waitKey(1) & 0xFF == ord('q'):  # ESC to exit
        break

cap.release()
cv2.destroyAllWindows()
