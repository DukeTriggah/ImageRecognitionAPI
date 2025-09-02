from flask import Blueprint, request, jsonify
from model.model import predict_image

predict_bp = Blueprint("predict", __name__)

@predict_bp.route("/predict", methods=["POST"])
def predict():
    file = request.files["file"]
    result = predict_image(file)
    return jsonify(result)
