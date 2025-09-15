# In this file you grab the image file that was uploaded by the user
# Import the prediction model functions from the model file
# Nomalize the image if need be
# Resize images if need be
# Return an error message if there is no file or return the prediction results

from flask import Blueprint, request, jsonify
from model.model import predict_image

predict_bp = Blueprint("predict", __name__)

@predict_bp.route("/predict", methods=["POST"])
def predict():
    # check if a file was uploaded
    if "file" not in request.files:
        return jsonify({"error": "No file provided"}), 400

    else:
        file = request.files["file"]