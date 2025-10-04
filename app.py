# app.py
from flask import Flask, request, jsonify
from pollution_predictor import CairoPollutionPredictor  # ← Fix class name
from earch_engine_predictor import EarthEnginePredictor
app = Flask(__name__)

# Initialize predictor
predictor = EarthEnginePredictor()  # ← Use correct class name

@app.route('/api/health', methods=['GET'])
def health_check():
    return jsonify({"status": "healthy", "models_loaded": predictor.reg_model is not None})

@app.route('/api/predict', methods=['POST'])
def predict_pollution():
    try:
        data = request.get_json()
        start_time = data.get('start_time')
        hours = data.get('hours', 24)
        
        if not start_time:
            return jsonify({"error": "start_time is required"}), 400
        
        result = predictor.predict(start_time, hours)
        return jsonify(result)
        
    except Exception as e:
        return jsonify({"error": str(e)}), 500
@app.route("/api/getPollutionData", methods=["GET"])
def get_pollution_data():
    start_time = request.args.get("start_time")
    hours = int(request.args.get("hours", 24))
    
    if not start_time:
        return jsonify({"error": "start_time parameter is required"}), 400
    
    try:
        result = predictor.predict(start_time, hours)
        return jsonify(result)
    except Exception as e:
        return jsonify({"error": str(e)}), 500
@app.route("/api/getWeatherData", methods=["GET"])
def get_weather_data():
    date = request.args.get("date")
    latitude = float(request.args.get("latitude", 30.0444))  # Default to Cairo
    longitude = float(request.args.get("longitude", 31.2357))  # Default to Cairo
    
    if not date:
        return jsonify({"error": "date parameter is required"}), 400
    
    try:
        weather_data = predictor.get_earth_engine_data(date, latitude, longitude)
        return jsonify(weather_data)
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True, port=5000)