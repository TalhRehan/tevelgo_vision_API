# from insightface.app import FaceAnalysis
# import numpy as np
# import cv2
# from PIL import Image
# import os
#
# # Initialize InsightFace
# face_app = FaceAnalysis(name='buffalo_l')
# face_app.prepare(ctx_id=-1, det_size=(1024, 1024))
#
#
# def load_image_from_path(img_path: str) -> np.ndarray:
#     if not os.path.exists(img_path):
#         raise FileNotFoundError(f"Image not found at: {img_path}")
#     img = Image.open(img_path).convert("RGB")
#     img = np.array(img)
#     img = cv2.cvtColor(img, cv2.COLOR_RGB2BGR)
#     return img
#
#
# def crop_face_from_bbox(img: np.ndarray, bbox: list) -> np.ndarray:
#     x1, y1, x2, y2 = map(int, bbox)
#     cropped = img[y1:y2, x1:x2]
#     return cropped
#
#
# def get_face_embedding_from_image_path(image_path: str, show_crop: bool = True) -> list | None:
#     img = load_image_from_path(image_path)
#
#     # Optional sharpening
#     kernel = np.array([[0, -1, 0],
#                        [-1, 5, -1],
#                        [0, -1, 0]])
#     img = cv2.filter2D(img, -1, kernel)
#
#     # Resize up if too small
#     h, w = img.shape[:2]
#     if max(h, w) < 800:
#         img = cv2.resize(img, None, fx=1.5, fy=1.5, interpolation=cv2.INTER_CUBIC)
#
#     # Detect faces
#     faces = face_app.get(img)
#     if not faces:
#         print("[DEBUG] No face detected.")
#         return None
#
#     # Pick largest face
#     face = max(faces, key=lambda f: (f.bbox[2] - f.bbox[0]) * (f.bbox[3] - f.bbox[1]))
#
#     # Crop face
#     cropped_face = crop_face_from_bbox(img, face.bbox)
#
#     # Show cropped face (PIL fallback)
#     if show_crop:
#         Image.fromarray(cv2.cvtColor(cropped_face, cv2.COLOR_BGR2RGB)).show()
#
#     return face.embedding.tolist()
#
#
#
# # --------- Test the function locally -----------
# if __name__ == "__main__":
#     image_path = "IMG_3731.jpg"  # <- Replace with your image path
#     embedding = get_face_embedding_from_image_path(image_path)
#     if embedding:
#         print("[INFO] Face embedding vector length:", len(embedding))
#         print("[INFO] First 5 values:", embedding[:5])
# from azure.data.tables import TableServiceClient
#
# conn_str ="DefaultEndpointsProtocol=https;AccountName=tevelgovisiaid;AccountKey=PZDVPJ4k8k7zxKuU15wxgpGrOLYLlZcP03JICNWjNvqqJSmqvADlGGaP0/vhFn/nRPyz5PD5y1dw+AStC6Om0w==;EndpointSuffix=core.windows.net"
# client = TableServiceClient.from_connection_string(conn_str)
#
# try:
#     table_client = client.get_table_client("VehicleLogs")
#     print("Table exists")
#     table_client.get_entity(partition_key="X", row_key="Y")  # Test with any value
# except Exception as e:
#     print(e)
import cv2
import numpy as np
import argparse
from insightface.app import FaceAnalysis

# Initialize face analysis model
face_app = FaceAnalysis(name='buffalo_l', providers=['CPUExecutionProvider'])
face_app.prepare(ctx_id=0)

def decode_image_bytes(image_bytes):
    np_arr = np.frombuffer(image_bytes, np.uint8)
    return cv2.imdecode(np_arr, cv2.IMREAD_COLOR)

def get_face_embedding_with_visual(path: str):
    # Read image
    img = cv2.imread(path)
    if img is None:
        raise ValueError("Invalid image path or unable to load image.")

    original_img = img.copy()

    # Apply sharpening
    sharpen_kernel = np.array([[0, -1, 0],
                               [-1, 5, -1],
                               [0, -1, 0]])
    img = cv2.filter2D(img, -1, sharpen_kernel)

    # Resize if needed
    h, w = img.shape[:2]
    if max(h, w) < 800:
        img = cv2.resize(img, None, fx=1.5, fy=1.5, interpolation=cv2.INTER_CUBIC)

    # Detect faces
    faces = face_app.get(img)
    if not faces:
        print("❌ No face detected.")
        return

    # Pick the largest face
    face = max(faces, key=lambda f: (f.bbox[2] - f.bbox[0]) * (f.bbox[3] - f.bbox[1]))

    # Draw bounding box on original image
    x1, y1, x2, y2 = map(int, face.bbox)
    cv2.rectangle(original_img, (x1, y1), (x2, y2), (0, 255, 0), 2)
    cv2.imshow("Detected Face in Image", original_img)

    # Manually crop the face using bounding box
    cropped = img[y1:y2, x1:x2]
    cv2.imshow("Cropped Face for Embedding", cropped)

    # Print embedding info
    print("✅ Face detected.")
    print("Embedding shape:", face.embedding.shape)

    cv2.waitKey(0)
    cv2.destroyAllWindows()

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Verify face detection and crop for embedding.")
    parser.add_argument("image_path", help="Path to the image file")
    args = parser.parse_args()

    get_face_embedding_with_visual(args.image_path)

