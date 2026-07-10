# Quick Start

1. Create and activate a virtual environment

```bash
python3 -m venv venv
source venv/bin/activate
```

2. Install Python dependencies

```bash
pip install -r requirements.txt
```


3. (Optional) Prepare Spark + HDFS for full engine
- Install Java and Apache Spark
- Ensure Hadoop/HDFS is running and place CSV files under `hdfs://localhost:9000/input`:
  - `DataSet.csv`
  - `job_summary.csv`
  - `job_skills.csv`
  - `linkedin_job_postings.csv`

HDFS options
- Run a local single-node HDFS (pseudo-distributed) or use Docker images for a quick HDFS+Spark setup.
- Alternatively, skip HDFS by placing the CSVs in a local folder and set `HDFS_BASE` in `sniper_engine.py` to a local path (examples below).

Example: switch to local files (no HDFS)
- Create an `input` folder at the repo root and copy CSVs there.
- Edit `sniper_engine.py` and change:

```python
HDFS_BASE = "hdfs://localhost:9000/input"
```

to:

```python
HDFS_BASE = "file:///" + os.path.abspath("./input")
```

Or simply:

```python
HDFS_BASE = "./input"
```

If you don't have HDFS/Spark available, skip step 3 and use the UI heuristic (fast inference).

4. Run the web UI (development mode)

```bash
python3 app.py
```

Open http://localhost:5000 in your browser.

5. Trigger endpoints
- Launch PySpark engine (may take time):

```bash
curl -X POST http://localhost:5000/run-analysis
```

- Quick single-text inference (heuristic):

```bash
curl -X POST http://localhost:5000/predict-single \
  -H "Content-Type: application/json" \
  -d '{"text":"Looking for devs, pay via crypto (USDT)"}'
```

Troubleshooting
- If the engine fails, inspect `latest_result.json` and console output.
- Edit `HDFS_BASE` in [sniper_engine.py](sniper_engine.py) to point to local CSVs if you prefer not to use HDFS.
