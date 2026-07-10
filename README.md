<p align="center">
  <img src="assets/banner.png" width="100%">
</p>

<h1 align="center">SNIPER v4.0 — Tactical Fake Job Detection System</h1>

<p align="center"><b>AI-Powered Fake Internship & Job Detection using PySpark, Machine Learning, NLP and Flask</b></p>

![Python](https://img.shields.io/badge/Python-3.8%2B-blue?logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-2.0+-black?logo=flask)
![PySpark](https://img.shields.io/badge/PySpark-3.0+-orange?logo=apache-spark)
![Machine Learning](https://img.shields.io/badge/Machine-Learning-brightgreen)
![NLP](https://img.shields.io/badge/NLP-TF--IDF-blue)

## 📑 Table of Contents
- Project Overview
- Problem Statement
- Key Features
- Technology Stack
- 🖥️ User Interface
- System Architecture
- Installation
- Usage
- ML Pipeline
- API
- Future Improvements

## 🎯 Problem Statement

The proliferation of fake job postings and scam internships costs job seekers time, money, and opportunity. Key challenges:

- **Scale:** Millions of job postings daily across platforms—manual review impossible
- **Sophistication:** Scammers evolve techniques; simple keyword matching insufficient
- **Speed:** Verification must happen in seconds, not hours
- **Accuracy:** False positives frustrate legitimate candidates; false negatives expose vulnerabilities

SNIPER solves this through:
- **Automated detection** using trained ML models on historical scam data
- **Hybrid analysis** combining statistical learning with domain-specific heuristics
- **Real-time inference** for instant candidate protection
- **Explainability** showing which factors triggered an alert

---

## ✨ Key Features

### 1. **Hybrid ML + Heuristic Pipeline**
- RandomForest classifier trained on labeled fraud/legitimate datasets
- 9 high-confidence red flags: payment methods (Zelle, PayPal, crypto), communication channels (Telegram, WhatsApp)
- Boosting logic: +15% confidence per red flag detection (max 45% boost)
- Final score combines ML confidence (base) + heuristic boost (additive)

### 2. **TF-IDF Feature Extraction**
- Regex tokenization with stop-word removal
- Hashing trick: 1000-dimensional feature vectors (optimized for speed vs. accuracy)
- IDF weighting captures term rarity and discriminative power

### 3. **Class Imbalance Handling**
- Weighted training: scam samples boosted by 1.5×, real samples at baseline
- Ensures model learns minority fraud patterns without overfitting

### 4. **PySpark Distributed Processing**
- Processes multi-million-row datasets efficiently
- Broadcast joins for fast cross-dataset correlation
- 5% stratified sampling with caching for rapid iteration
- Configurable memory profile (2GB driver, 1GB executor)

### 5. **Real-Time Web Interface**
- Tactical/military-inspired UI with animated radar visualization
- Two-phase workflow:
  - **Launch Sniper**: Train model on fresh data, generate metrics
  - **Scan for Scam Patterns**: Instant prediction on single job posting
- Live HUD displays confidence scores, threat matrix, risk factors

### 6. **Metrics & Explainability**
- Outputs: Accuracy, F1 Score, Confusion Matrix (TP/TN/FP/FN)
- Per-prediction factors: base ML confidence, red-flag boosts, final verdict
- JSON-based result persistence for audit trails

### 7. **HDFS Integration**
- Reads multi-source datasets: labeled fraud data, job summaries, skills, LinkedIn postings
- Supports both distributed HDFS and local filesystem (configurable)
- Broadcast joins eliminate expensive network shuffles

---



## 🖥️ User Interface

### 📊 Tactical Dashboard

<p align="center">
<img src="assets/dashboard.png" width="95%">
</p>

The dashboard provides a centralized command center for launching the detection engine, monitoring model metrics, and viewing threat intelligence in real time.

### ✅ Authentic Job Detection

<p align="center">
<img src="assets/authentic-job.png" width="90%">
</p>

Legitimate job postings are classified as **Authentic Target** with confidence scores generated from the hybrid ML and heuristic engine.

### 🚨 Fraud Detection

<p align="center">
<img src="assets/scam-job.png" width="90%">
</p>

Fraudulent postings are flagged with a high-confidence threat score and highlighted risk indicators to help users avoid recruitment scams.


## 🏗️ System Architecture

```mermaid
graph TB
    UI["Web UI<br/>(Flask + Tailwind)"]
    
    subgraph "Phase 1: Training Pipeline"
        Route1["POST /run-analysis"]
        Task1["TASK 1: Spark Init<br/>Load HDFS Datasets"]
        Task2["TASK 2: Data Cleaning<br/>Label Standardization"]
        Task3["TASK 3: Class Balancing<br/>Weight Computation"]
        Task4["TASK 4: TF-IDF Pipeline<br/>RandomForest Training"]
        Task4a["TASK 4.5: Metrics Gen<br/>Accuracy, F1, Matrix"]
        Metrics["latest_result.json"]
    end
    
    subgraph "Phase 2: Inference"
        Route2["POST /predict-single"]
        Task5["Fast Heuristic<br/>Red-Flag Detection"]
        Boost["Score Boosting<br/>+15% per flag"]
        Threshold["Final Verdict<br/>Score > 0.70"]
    end
    
    subgraph "Phase 5: Unlabeled Scanning"
        Task6["TASK 6: LinkedIn Universe<br/>Multi-join Broadcast"]
        Scan["Predict Scams<br/>Rank by Score"]
        TopScams["Display Top 10<br/>Threats"]
    end
    
    UI -->|"Trigger Training"| Route1
    Route1 --> Task1
    Task1 --> Task2
    Task2 --> Task3
    Task3 --> Task4
    Task4 --> Task4a
    Task4a --> Metrics
    Metrics -->|"Return Metrics"| UI
    
    UI -->|"Text Input"| Route2
    Route2 --> Task5
    Task5 --> Boost
    Boost --> Threshold
    Threshold -->|"Verdict"| UI
    
    Task4 --> Task6
    Task6 --> Scan
    Scan --> TopScams
    TopScams -->|"Console Output"| UI
```

---

## 🛠️ Technology Stack

| Component | Technology | Purpose |
|-----------|-----------|---------|
| **Web Framework** | Flask 2.0+ | REST API endpoints, route handling |
| **Frontend** | HTML5, Tailwind CSS | Tactical UI, animations, radar visualization |
| **Big Data Processing** | PySpark 3.0+ | Distributed ML pipeline, scalable training |
| **Feature Engineering** | TF-IDF (HashingTF + IDF) | Text vectorization, 1000 dimensions |
| **ML Algorithm** | RandomForest (15 trees) | Classification, fraud detection |
| **Data Source** | HDFS / Local Filesystem | Multi-source dataset ingestion |
| **Language** | Python 3.8+ | Engine implementation |
| **Serialization** | JSON | Metrics export, result persistence |

---

## 📁 Project Structure

```
fake-job-detector/
├── app.py                          # Flask application (2 endpoints + UI routing)
├── sniper_engine.py                # PySpark ML pipeline (6 TASKS)
├── requirements.txt                # Python dependencies
├── latest_result.json              # Last training run metrics (generated)
├── README.md                       # This file
├── QUICKSTART.md                   # Setup & run guide
├── .vscode/
│   └── settings.json               # IDE configuration
└── templates/
    └── index.html                  # Tactical UI dashboard (356 lines)
```

---

## 🚀 Installation

### Prerequisites

- **Python:** 3.8 or higher
- **Java:** 8 or 11 (required for PySpark)
- **Spark:** 3.x+ (installed automatically via `pip install pyspark`)
- **Optional:** HDFS cluster or Docker image (if using distributed data)

### Step 1: Clone Repository

```bash
git clone https://github.com/Rakhal06/fake-job-detector.git
cd fake-job-detector
```

### Step 2: Create Virtual Environment

```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: (Optional) Prepare Datasets

For full training pipeline, place datasets in HDFS or locally:

```
input/
├── DataSet.csv              # Labeled fraud/legitimate jobs
├── job_summary.csv          # Job descriptions from LinkedIn
├── job_skills.csv           # Skill requirements
└── linkedin_job_postings.csv # Job posting metadata
```

If using local files instead of HDFS:
1. Create `input/` folder in project root
2. Add CSVs above
3. Edit `sniper_engine.py`, line 26:

```python
# Change from:
HDFS_BASE = "hdfs://localhost:9000/input"

# To:
HDFS_BASE = "./input"  # or file:///absolute/path/to/input
```

### Step 5: Run Application

```bash
python3 app.py
```

Server starts at: **http://localhost:5000**

---

## 📖 Usage

### Web Interface

1. **Open Dashboard:** Navigate to `http://localhost:5000`
2. **Tactical Features:**
   - Animated radar visualization
   - Real-time metrics HUD
   - Color-coded threat indicators (green=safe, red=threat)

### Two Main Workflows

#### Workflow 1: Train & Evaluate Model

```
[Web UI] → [Click "Launch Sniper"] → [PySpark Engine Trains] → [Metrics Display]
```

- Time: 1-10 minutes depending on dataset size
- Output: Accuracy, F1 Score, Confusion Matrix
- Files: Saves to `latest_result.json`

#### Workflow 2: Predict Single Job Posting

```
[Paste Job Description] → [Click "Scan for Scam Patterns"] → [Instant Verdict]
```

- Time: <500ms (heuristic-only, no Spark)
- Output: Verdict (REAL/SCAM), Confidence %, Risk Factors
- No model training required

### API Endpoints

#### GET `/`
Returns the tactical dashboard UI.

```bash
curl http://localhost:5000/
```

#### POST `/run-analysis`
Trains the PySpark model and returns metrics.

**Request:**
```bash
curl -X POST http://localhost:5000/run-analysis
```

**Response:**
```json
{
  "status": "success",
  "accuracy": "0.7815",
  "f1_score": "0.8363",
  "tp": 115,
  "tn": 203,
  "fp": 28,
  "fn": 5
}
```

#### POST `/predict-single`
Predicts if a single job posting is fraudulent.

**Request:**
```bash
curl -X POST http://localhost:5000/predict-single \
  -H "Content-Type: application/json" \
  -d '{
    "text": "Urgent hiring! $500/day, no experience needed. Pay via Telegram and USDT."
  }'
```

**Response:**
```json
{
  "status": "success",
  "verdict": "🚩 SCAM DETECTED",
  "confidence": "82.0%"
}
```

**Logic:**
1. Extract red flags: ["telegram", "usdt"] = 2 matches
2. Base score: 0.42 (heuristic baseline)
3. Boost: 2 × 0.15 = +0.30
4. Final: 0.42 + 0.30 = 0.72 > 0.70 threshold → **SCAM**

---

## 🧠 ML Pipeline Explained

### Step 1: Data Ingestion & Cleaning (TASK 1-2)

```python
# Load from HDFS (or local)
df_dataset  = spark.read.csv(f"{HDFS_BASE}/DataSet.csv", ...)
df_summary  = spark.read.csv(f"{HDFS_BASE}/job_summary.csv", ...)

# Standardize labels: "t"/"true"/"1" → 1.0, "f"/"false"/"0" → 0.0
df_labeled = df_temp.withColumn("label", 
    F.when(F.col("clean_label").isin("t", "true", "1"), 1.0)
     .when(F.col("clean_label").isin("f", "false", "0"), 0.0)
)
```

### Step 2: Class Balancing (TASK 3)

Addresses imbalance between fraud and legitimate samples:

```python
scam_weight = (total_rows / (2.0 * scam_rows)) * 1.5  # 1.5× boost for scams
real_weight = (total_rows / (2.0 * real_rows))

# Training emphasizes minority fraud patterns
df_weighted = df.withColumn("weight", 
    F.when(F.col("label") == 1.0, F.lit(scam_weight))
     .otherwise(F.lit(real_weight))
)
```

### Step 3: Feature Engineering (TASK 4)

```
Text Input
    ↓
RegexTokenizer (split by non-word chars)
    ↓
StopWordsRemover (remove "the", "a", "an", etc.)
    ↓
HashingTF (1000 dimensions, collision-safe)
    ↓
IDF (weight by rarity)
    ↓
[1000-dim Feature Vector]
```

**Example:**
```
Input:  "Looking for React dev. Pay via Telegram."
Tokens: ["looking", "react", "dev", "pay", "telegram"]
After TF-IDF: [0.0, ..., 0.34, ..., 0.67, ..., 0.89]  (1000 dims)
```

### Step 4: Classification (TASK 4)

```python
rf_algo = RandomForestClassifier(
    numTrees=15,           # 15 decision trees
    maxDepth=5,            # Shallow trees prevent overfitting
    weightCol="weight",    # Use class weights
    seed=42                # Reproducibility
)
rf_algo.setThresholds([0.55, 0.45])  # Bias toward fraud detection
```

### Step 5: Hybrid Scoring (TASK 5)

```python
RED_FLAGS = ["telegram", "whatsapp", "zelle", "cashapp", "gpay", 
             "phonepe", "usdt", "crypto", "upi"]

# ML confidence from RandomForest
ML_Confidence = model.predict_proba(features)[1]  # P(scam)

# Heuristic boost
Red_Flag_Boost = sum(0.15 for flag in RED_FLAGS if flag in text)

# Final verdict
Final_Score = ML_Confidence + Red_Flag_Boost
Verdict = "SCAM" if Final_Score > 0.70 else "REAL"
```

### Step 6: Evaluation (TASK 4.5)

```python
# Metrics on held-out test set
Accuracy = (TP + TN) / (TP + TN + FP + FN)
F1_Score = 2 × (Precision × Recall) / (Precision + Recall)

# Confusion Matrix
┌─────────────────────┐
│       PREDICTED     │
│   REAL  │   SCAM    │
─────────────────────
A  TN    │   FP      │ = ACTUAL REAL
C      ─────────────────
T  FN    │   TP      │ = ACTUAL SCAM
└─────────────────────┘
```

---

## 🔧 Configuration

### Spark Memory & Performance

Edit `sniper_engine.py`, lines 17-22:

```python
spark = SparkSession.builder \
    .config("spark.driver.memory", "2g")      # Driver JVM
    .config("spark.executor.memory", "1g")    # Worker JVM
    .config("spark.python.worker.memory", "512m")
    .config("spark.sql.shuffle.partitions", "4")  # Parallelism
    .getOrCreate()
```

**Tuning Guide:**
- **Low RAM (2-4GB total):** Use 512m driver, 256m executor, 2 partitions
- **Standard (8GB total):** Use 2g driver, 1g executor, 4-8 partitions
- **High RAM (16GB+):** Use 4g driver, 2g executor, 16 partitions

### HDFS Configuration

Change data source (line 26):

```python
# Option 1: HDFS (distributed cluster)
HDFS_BASE = "hdfs://namenode:9000/input"

# Option 2: Local files
HDFS_BASE = "./input"

# Option 3: Absolute path
HDFS_BASE = "file:///home/user/data/input"
```

### Model Hyperparameters

Edit `sniper_engine.py`, lines 86-93:

```python
rf_algo = RandomForestClassifier(
    numTrees=15,              # Increase for accuracy, decreases speed
    maxDepth=5,               # Lower = simpler trees, less overfitting
    seed=42,                  # Fixed for reproducibility
)
rf_algo.setThresholds([0.55, 0.45])  # Prediction threshold (bias)
```

### Red Flag Keywords

Edit `sniper_engine.py`, line 122:

```python
RED_FLAGS = [
    "telegram", "whatsapp",      # Communication
    "zelle", "cashapp", "gpay",  # Payment methods
    "phonepe", "usdt", "crypto", "upi"  # Digital currency
]
```

---

## 📊 Screenshots & UI Elements

### Dashboard Overview
**[Interactive radar with metrics HUD showing confidence accuracy (78.1%), F1 score (0.8363), threat matrix]**

### Job Analysis Workflow
**[Text input dialog with "Paste job description here..." placeholder]**
↓
**[Scan for Scam Patterns button triggers analysis]**
↓
**["AUTHENTIC TARGET" or "SPAM ALERT THREAT DETECTED" output with confidence score]**

### Real-Time Threat Display
**[Animated radar sweep, color transitions: green → yellow → red based on threat level]**
**[Status indicator: "SYSTEM: MISSION READY"]**

---

## 🔍 Detection Pipeline Workflow

```
Input: Job Posting Text
    ↓
┌─────────────────────────────────────┐
│ Phase 1: Heuristic Pre-Scan (Fast) │
│ ├─ Red-flag keyword matching       │
│ ├─ Payment method detection        │
│ └─ Communication channel check     │
└─────────────────────────────────────┘
    ↓
┌─────────────────────────────────────┐
│ Phase 2: ML Scoring (Optional)     │
│ ├─ Text → 1000-dim TF-IDF vector   │
│ ├─ RandomForest prediction         │
│ └─ Base confidence computation     │
└─────────────────────────────────────┘
    ↓
┌─────────────────────────────────────┐
│ Phase 3: Hybrid Fusion             │
│ ├─ ML_Confidence + Heuristic_Boost │
│ ├─ Apply threshold (0.70)          │
│ └─ Generate final verdict          │
└─────────────────────────────────────┘
    ↓
Output: {
    "verdict": "SCAM" | "REAL",
    "confidence": 0.0 - 1.0,
    "factors": ["red_flag_1", "red_flag_2"],
    "explanation": "..."
}
```

---

## 🚀 Performance Metrics

| Metric | Value | Notes |
|--------|-------|-------|
| **Single Prediction Latency** | <500ms | Heuristic-only, no Spark |
| **Training Time (1000 samples)** | 1-2 min | PySpark overhead included |
| **Training Time (100k samples)** | 5-10 min | Full pipeline, 5% sampling |
| **Model Accuracy** | ~78% | On held-out test set |
| **F1 Score** | ~0.84 | Balanced precision/recall |
| **Memory Footprint (Spark)** | 2GB driver + 1GB executor | Configurable |
| **Feature Vector Dimensions** | 1000 | TF-IDF hashing |

---

## 🎯 Common Use Cases

### 1. **Real-Time Job Portal Integration**
```python
# On job posting submission
job_text = user_input.get("description")
result = requests.post("http://localhost:5000/predict-single", 
                      json={"text": job_text})
if result.json()["verdict"] == "SCAM":
    notify_moderators()
    flag_posting()
```

### 2. **Batch Scanning Campaign**
```python
# Process 1000s of existing postings weekly
for batch in chunks(all_jobs, 1000):
    results = spark.createDataFrame(batch).repartition(10)
    predictions = model.transform(results)
    top_scams = predictions.filter("Final_Score > 0.80").collect()
```

### 3. **Model Retraining Pipeline**
```bash
# Nightly: Retrain on new data + fresh labels
python3 app.py  # Start server
curl -X POST http://localhost:5000/run-analysis  # Trigger training
# Copy metrics for monitoring
```

---

## 🔐 Security & Privacy Considerations

- **Input Validation:** Text input sanitized before ML processing
- **No Data Persistence:** Job texts not stored (stateless predictions)
- **HDFS Access:** Ensure proper Kerberos/Hive authentication in production
- **JSON Results:** Contains no PII—safe to log and audit

---

## 🛠️ Troubleshooting

### Issue: "ModuleNotFoundError: No module named 'pyspark'"
**Solution:**
```bash
pip install --upgrade pyspark findspark
```

### Issue: "HDFS Connection Refused"
**Solution:** Either start HDFS or switch to local files:
```python
HDFS_BASE = "./input"  # Use local folder instead
```

### Issue: "Out of Memory" error
**Solution:** Reduce Spark memory or increase sampling:
```python
# In sniper_engine.py line 53
df_sampled = df_clean_train.sample(fraction=0.02, seed=42)  # 2% instead of 5%
```

### Issue: Model Training Hangs
**Solution:** Check Spark logs:
```bash
# Monitor Spark UI at http://localhost:4040
spark-submit --verbose sniper_engine.py
```

---

## 📈 Future Improvements

- [ ] **Distributed Inference:** Deploy model to Spark Streaming for real-time pipeline
- [ ] **Ensemble Models:** Add Gradient Boosting, SVM for better accuracy
- [ ] **Advanced NLP:** Integrate word embeddings (Word2Vec/FastText) for semantic understanding
- [ ] **Explainability:** SHAP values for per-prediction feature importance
- [ ] **Database Backend:** PostgreSQL for result persistence and audit logs
- [ ] **API Authentication:** JWT tokens for production deployment
- [ ] **Containerization:** Docker + Kubernetes for scalable deployment
- [ ] **A/B Testing:** Track model performance across data distributions
- [ ] **User Feedback Loop:** Retrain on user corrections to improve over time
- [ ] **Mobile App:** Native iOS/Android for on-device detection

---

## 🤝 Contributing

Contributions welcome! Please follow these guidelines:

1. **Fork** the repository
2. **Create** a feature branch: `git checkout -b feature/your-feature`
3. **Implement** changes with tests
4. **Commit** with clear messages: `git commit -m "Add feature: description"`
5. **Push** to branch: `git push origin feature/your-feature`
6. **Open** a Pull Request

### Development Setup

```bash
# Clone your fork
git clone https://github.com/Rakhal06/Fake-Internship-Job-Detector.git
cd fake-job-detector

# Create feature branch
git checkout -b feature/new-detection-rule

# Install dev dependencies
pip install -r requirements.txt pytest

# Run tests
pytest tests/

# Commit and push
git add .
git commit -m "Add new red-flag detection for 'instant payment'"
git push origin feature/new-detection-rule
```

---

## 👤 Author

**B. Rakhal Krishna**  
B.Tech – Artificial Intelligence & Data Science
Indian Institute of Information Technology Dharwad  

- 🔗 **GitHub:** [@Rakhal06](https://github.com/Rakhal06)
- 💼 **LinkedIn:** [your-linkedin-profile](https://www.linkedin.com/in/your-linkedin)
- 📧 **Email:** b.rakhalkrishna06@gmail.com
- 🌐 **Portfolio:** [yourportfolio.com](https://yourportfolio.com)

---

## 📚 References & Resources

- [PySpark ML Documentation](https://spark.apache.org/docs/latest/ml-guide.html)
- [scikit-learn TF-IDF Guide](https://scikit-learn.org/stable/modules/feature_extraction.html#tfidf-term-weighting)
- [Flask Quickstart](https://flask.palletsprojects.com/en/2.3.x/)
- [Tailwind CSS](https://tailwindcss.com/)
- [Apache Spark Tuning Guide](https://spark.apache.org/docs/latest/tuning.html)

---

## 💡 Acknowledgments

- Job dataset sources: Kaggle, LinkedIn open data
- Inspired by real-world fraud detection systems in fintech and e-commerce
- Community feedback and testing

---

**Last Updated:** July 2026  
**Status:** Production Ready  
**Maintenance:** Active

---

