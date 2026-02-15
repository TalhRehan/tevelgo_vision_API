import requests

# ✅ Replace with your actual local FastAPI server URL
#BASE_URL = "http://192.168.10.16:8000"
BASE_URL = "http://20.51.109.105:4200" #Virtual machine wala url

# ✅ Replace with actual paths to your test images
PEDESTRIAN_IMAGE_PATH = "talha.jpg"
VEHICLE_IMAGE_PATH = "IMG_3760.jpg"


def test_pedestrian_verification():
    print("🚶 Testing Pedestrian Verification...")
    try:
        with open(PEDESTRIAN_IMAGE_PATH, "rb") as img_file:
            files = {"image": ("pedestrian.jpg", img_file, "image/jpeg")}
            response = requests.post(f"{BASE_URL}/detect_faces/", files=files)
            print("Status Code:", response.status_code)
            try:
                print("Response JSON:", response.json())
            except Exception:
                print("Response TEXT:", response.text)
    except FileNotFoundError:
        print(f"❌ File not found: {PEDESTRIAN_IMAGE_PATH}")
    print("-" * 60)


def test_vehicle_verification():
    print("🚗 Testing Vehicle Verification...")
    try:
        with open(VEHICLE_IMAGE_PATH, "rb") as img_file:
            files = {"image": ("vehicle.jpg", img_file, "image/jpeg")}
            response = requests.post(f"{BASE_URL}/verify-vehicle/", files=files)
            print("Status Code:", response.status_code)
            try:
                print("Response JSON:", response.json())
            except Exception:
                print("Response TEXT:", response.text)
    except FileNotFoundError:
        print(f"❌ File not found: {VEHICLE_IMAGE_PATH}")
    print("-" * 60)


if __name__ == "__main__":
    test_pedestrian_verification()
    test_vehicle_verification()




#test_logs.py


# test_logs.py
#
# from flask import Flask, jsonify
# from utils.azure_table import fetch_vehicle_logs, fetch_pedestrian_logs
#
# app = Flask(__name__)
#
# @app.route('/view/vehicles', methods=['GET'])
# def view_vehicles():
#     try:
#         logs = fetch_vehicle_logs()
#         result = []
#         for log in logs:
#             result.append({
#                 "partition_key": log.get("PartitionKey"),
#                 "row_key": log.get("RowKey"),
#                 "timestamp": log.get("Timestamp"),
#                 "status": log.get("Status"),
#                 "type": log.get("Type"),
#                 "license_plate": log.get("LicensePlate"),
#                 "car_make": log.get("CarMake"),
#                 "car_model": log.get("CarModel"),
#                 "face_match": log.get("FaceMatch"),
#                 "plate_match": log.get("PlateMatch"),
#                 "matched_user_id": log.get("MatchedUserID")
#             })
#         return jsonify(result)
#     except Exception as e:
#         return jsonify({"error": str(e)}), 500
#
# @app.route('/view/pedestrians', methods=['GET'])
# def view_pedestrians():
#     try:
#         logs = fetch_pedestrian_logs()
#         result = []
#         for log in logs:
#             result.append({
#                 "partition_key": log.get("PartitionKey"),
#                 "row_key": log.get("RowKey"),
#                 "timestamp": log.get("Timestamp"),
#                 "status": log.get("Status"),
#                 "type": log.get("Type")
#             })
#         return jsonify(result)
#     except Exception as e:
#         return jsonify({"error": str(e)}), 500
#
# if __name__ == '__main__':
#     app.run(debug=True, host='0.0.0.0', port=5005)
#
# 🚨 DEBUGGING SCRIPT: Only for manual testing from local file, delete before production
#import requests

# # Change this to match where your FastAPI server is running
# url = "http://192.168.10.17:8000/verify-vehicle/"
#
# # Path to the test image on your local machine
# image_path = "images.jpeg"  # 🔁 Replace with your image path
#
# # Prepare the file to send in the POST request
# with open(image_path, "rb") as f:
#     files = {"image": ("test_vehicle.jpg", f, "image/jpeg")}
#     response = requests.post(url, files=files)
#
# # Print the response
# print("Status Code:", response.status_code)
# print("Response JSON:", response.json())