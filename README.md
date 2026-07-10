# Hybrid Sniper — UI + BDA

Lightweight Flask UI and PySpark-based hybrid engine for detecting scam job postings.

**Features:**
- Web UI to trigger training and run single-text inference
- PySpark training pipeline (text processing + RandomForest)
- Heuristic red-flag boosting for fast inference

**Repository layout**
- [app.py](app.py) — Flask web UI and API routes
- [sniper_engine.py](sniper_engine.py) — PySpark training & inference engine
- [latest_result.json](latest_result.json) — last run metrics (written by engine)
- [templates/index.html](templates/index.html) — UI frontend


Prerequisites
- Python 3.8+
- Java 8/11 (required by Spark)
- Apache Spark (3.x+) and Hadoop/HDFS if you want to run the full engine

Quick Start
See [QUICKSTART.md](QUICKSTART.md) for a concise setup and run guide.

HDFS Support
- The sniper engine uses `HDFS_BASE = "hdfs://localhost:9000/input"` (set in `sniper_engine.py`) when running the full PySpark pipeline.
- Expected CSV files under the HDFS input path:
	- `DataSet.csv`
	- `job_summary.csv`
	- `job_skills.csv`
	- `linkedin_job_postings.csv`
- If you don't want to run HDFS, you can either:
	- Run a single-node HDFS (or Docker image) and place the CSVs there, or
	- Change `HDFS_BASE` to a local path (e.g. `file:///absolute/path/to/input` or `./input`) so Spark reads local files.

Testing HDFS from Python
- For quick HDFS checks from Python you can use `pyarrow` or the `hdfs` Python client (both optional). Example using `pyarrow`:

```python
from pyarrow import hdfs
fs = hdfs.connect('localhost', 9000)
print(fs.ls('/input'))
```

Notes
- For fast UI testing without Spark, use the UI's *Scan for Scam Patterns* button which uses a lightweight heuristic (no Spark required).

API Endpoints
- `GET /` — serves the UI
- `POST /run-analysis` — launches the PySpark engine in a subprocess and returns `latest_result.json`
- `POST /predict-single` — returns a quick heuristic prediction; accepts JSON `{ "text": "..." }`

License & Contact
This is a developer-focused repo — update and adapt for your environment. Ask if you want me to add a LICENSE or CI tasks.
