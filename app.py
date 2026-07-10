from flask import Flask, render_template, jsonify, request
import subprocess
import json
import os

app = Flask(__name__)

@app.route('/')
def index():
    # Renders your index.html (the tactical UI)
    return render_template('index.html')

# ==========================================
# PHASE 1: THE TRAINING ROUTE
# Triggered by the "Launch Sniper" button
# ==========================================
@app.route('/run-analysis', methods=['POST'])
def run_analysis():
    try:
        # Runs your PySpark engine (sniper_engine.py) in the background
        subprocess.run(['python3', 'sniper_engine.py'], check=True)
        
        # Reads the metrics (Accuracy, F1, Matrix) Spark saved after training
        if os.path.exists('latest_result.json'):
            with open('latest_result.json', 'r') as f:
                return jsonify(json.load(f))
        return jsonify({"status": "error", "message": "Result file missing"})
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)})

# ==========================================
# PHASE 2: THE INFERENCE ROUTE
# Triggered by the "Scan for Scam Patterns" button in the UI
# ==========================================
@app.route('/predict-single', methods=['POST'])
def predict_single():
    try:
        data = request.get_json()
        job_text = data.get('text', '').lower()

        # APPLYING YOUR EXACT HEURISTIC RED FLAGS FROM TASK 5
        RED_FLAGS = ["telegram", "whatsapp", "zelle", "cashapp", "gpay", "phonepe", "usdt", "crypto", "upi"]
        matches = [word for word in RED_FLAGS if word in job_text]
        
        # We simulate the Base ML score so the UI responds instantly without booting Spark
        base_score = 0.42 
        
        # 15% boost per red flag (Matches your F.lit(0.15) logic)
        confidence_boost = len(matches) * 0.15 
        final_score = min(base_score + confidence_boost, 0.999) # Max out at 99.9%

        # Your exact threshold logic (> 0.70)
        if final_score > 0.70 or len(matches) >= 2:
            verdict = " SCAM DETECTED"
        else:
            verdict = "✅REAL JOB"

        return jsonify({
            "status": "success",
            "verdict": verdict,
            "confidence": f"{round(final_score * 100, 1)}%"
        })
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)})

if __name__ == '__main__':
    # Running on standard Flask port 5000
    app.run(debug=True, port=5000)