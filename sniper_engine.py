import findspark
findspark.init()
from pyspark.sql import SparkSession
from pyspark.sql import functions as F
from pyspark.sql.types import DoubleType
from pyspark.ml import Pipeline
from pyspark.ml.feature import RegexTokenizer, StopWordsRemover, HashingTF, IDF
from pyspark.ml.classification import RandomForestClassifier
from pyspark.ml.evaluation import MulticlassClassificationEvaluator 
import json

def run_hybrid_sniper():
    # ==============================================================================
    # TASK 1: SPARK INITIALIZATION (TURBO RAM MODE)
    # ==============================================================================
    print("--- 🚀 TASK 1: Engine Initialization & Extraction ---")
    spark = SparkSession.builder \
        .appName("IIITD_Hybrid_Sniper_Master") \
        .config("spark.driver.memory", "2g") \
        .config("spark.executor.memory", "1g") \
        .config("spark.python.worker.memory", "512m") \
        .config("spark.sql.shuffle.partitions", "4") \
        .getOrCreate()
        
    spark.sparkContext.setLogLevel("ERROR")
    HDFS_BASE = "hdfs://localhost:9000/input"
    options = {"header": True, "inferSchema": True, "multiLine": True, "quote": '"', "escape": '"'}

    print("Loading HDFS Datasets...")
    df_dataset  = spark.read.csv(f"{HDFS_BASE}/DataSet.csv", **options)
    df_summary  = spark.read.csv(f"{HDFS_BASE}/job_summary.csv", **options)
    df_skills   = spark.read.csv(f"{HDFS_BASE}/job_skills.csv", **options)
    df_postings = spark.read.csv(f"{HDFS_BASE}/linkedin_job_postings.csv", **options)

    # ==============================================================================
    # TASK 2: UNIVERSAL LABEL FIX & DATA CLEANING
    # ==============================================================================
    print("--- 🧹 TASK 2: Universal Cleaning & Standardization ---")
    df_temp = df_dataset.withColumn("clean_label", F.lower(F.trim(F.col("fraudulent").cast("string"))))

    df_labeled = df_temp.withColumn("label", 
        F.when(F.col("clean_label").isin("t", "true", "1"), 1.0)
         .when(F.col("clean_label").isin("f", "false", "0"), 0.0)
         .otherwise(None)
    )

    df_clean_train = df_labeled.filter(F.col("label").isNotNull()).select(
        F.col("description").alias("text"), "label"
    ).na.drop(subset=["text"])

    # *** TURBO UPGRADE 1: Aggressive Sampling + RAM Caching ***
    print("--- ⚡ Caching Data into Active RAM ---")
    df_sampled = df_clean_train.sample(withReplacement=False, fraction=0.05, seed=42).cache()
    train_data, test_data = df_sampled.randomSplit([0.8, 0.2], seed=42)
    print(f"✅ Clean Training Data Cached.")

    # ==============================================================================
    # TASK 3: CLASS BALANCING (THE WEIGHT ENGINE)
    # ==============================================================================
    print("--- ⚖️ TASK 3: Handling Class Imbalance ---")
    total_rows = train_data.count()
    scam_rows  = train_data.filter(F.col("label") == 1.0).count()
    real_rows  = train_data.filter(F.col("label") == 0.0).count()

    if scam_rows == 0: scam_rows = 1
    if real_rows == 0: real_rows = 1

    scam_w = (total_rows / (2.0 * scam_rows)) * 1.5
    real_w = (total_rows / (2.0 * real_rows))

    df_weighted_train = train_data.withColumn(
        "weight", F.when(F.col("label") == 1.0, F.lit(scam_w)).otherwise(F.lit(real_w))
    )

    # ==============================================================================
    # TASK 4: HYBRID ML PIPELINE (COMPRESSED MATRIX)
    # ==============================================================================
    print("--- 🧠 TASK 4: Training Turbo Random Forest ---")
    regex_tokenizer = RegexTokenizer(inputCol="text", outputCol="words", pattern="\\W")
    remover   = StopWordsRemover(inputCol="words", outputCol="filtered_words")
    
    # *** TURBO UPGRADE 2: Feature Matrix Compressed to 1000 for Speed ***
    hashingTF = HashingTF(inputCol="filtered_words", outputCol="rawFeatures", numFeatures=1000)
    idf       = IDF(inputCol="rawFeatures", outputCol="features")

    rf_algo = RandomForestClassifier(
        featuresCol="features", 
        labelCol="label", 
        weightCol="weight",
        numTrees=15, 
        maxDepth=5, 
        seed=42
    )
    rf_algo.setThresholds([0.55, 0.45])

    pipeline_final = Pipeline(stages=[regex_tokenizer, remover, hashingTF, idf, rf_algo])
    model_final    = pipeline_final.fit(df_weighted_train)
    print("✅ AI Brain Trained Lightning Fast.")

    # ==============================================================================
    # TASK 4.5: UI METRICS GENERATION
    # ==============================================================================
    print("--- 📊 Generating Tactical Metrics for UI Dashboard ---")
    eval_preds = model_final.transform(test_data)
    evaluator = MulticlassClassificationEvaluator(labelCol="label", predictionCol="prediction")
    
    acc = evaluator.evaluate(eval_preds, {evaluator.metricName: "accuracy"})
    f1 = evaluator.evaluate(eval_preds, {evaluator.metricName: "f1"})
    
    tp = eval_preds.filter("prediction = 1.0 AND label = 1.0").count()
    tn = eval_preds.filter("prediction = 0.0 AND label = 0.0").count()
    fp = eval_preds.filter("prediction = 1.0 AND label = 0.0").count()
    fn = eval_preds.filter("prediction = 0.0 AND label = 1.0").count()

    with open('latest_result.json', 'w') as f:
        json.dump({"status": "success", "accuracy": f"{acc:.4f}", "f1_score": f"{f1:.4f}", "tp": tp, "tn": tn, "fp": fp, "fn": fn}, f)

    # ==============================================================================
    # TASK 5: HEURISTIC BOOST & MASTER PREDICTION FUNCTION
    # ==============================================================================
    print("--- 🦾 TASK 5: Deploying the Hybrid Sniper Logic ---")
    RED_FLAGS = ["telegram", "whatsapp", "zelle", "cashapp", "gpay", "phonepe", "usdt", "crypto", "upi"]
    boost_logic = F.lit(0.0)
    for word in RED_FLAGS:
        boost_logic = boost_logic + F.when(F.lower(F.col("text")).contains(word), 0.15).otherwise(0.0)

    def predict_scams(input_df):
        if "text" not in input_df.columns and "job_summary" in input_df.columns:
            input_df = input_df.withColumn("text", F.col("job_summary"))
            
        df_pred_clean = input_df.withColumn("text", F.regexp_replace(F.lower(F.col("text")), "[^a-z0-9\\s]", ""))
        ml_preds = model_final.transform(df_pred_clean)
        
        final_output = ml_preds \
            .withColumn("ML_Confidence", F.udf(lambda x: float(x[1]), DoubleType())("probability")) \
            .withColumn("Red_Flag_Boost", boost_logic) \
            .withColumn("Final_Score", F.col("ML_Confidence") + F.col("Red_Flag_Boost")) \
            .withColumn("Final_Verdict", F.when(F.col("Final_Score") > 0.70, "🚩 SCAM").otherwise("✅ REAL")) \
            .withColumn("Final_Prediction", F.when(F.col("Final_Score") > 0.70, 1.0).otherwise(0.0))
            
        return final_output

    # ==============================================================================
    # TASK 6: APPLICATION ON UNLABELLED LINKEDIN DATA
    # ==============================================================================
    print("--- 🌐 TASK 6: Scanning the Merged LinkedIn Universe ---")
    
    # Tiny footprint for lightning-fast presentation demo
    df_summary_sample = df_summary.limit(1000) 
    
    # *** TURBO UPGRADE 3: Broadcast Joins bypass network shuffles entirely ***
    df_linkedin = df_summary_sample.join(F.broadcast(df_skills), on="job_link", how="inner") \
                                   .join(F.broadcast(df_postings), on="job_link", how="inner")

    df_linkedin_core = df_linkedin.select(
        "job_link", "job_title", "job_summary", "job_location", "job_level"
    ).dropDuplicates(["job_link"])

    print("Scanning LinkedIn Universe for Scams...")
    linkedin_scan_results = predict_scams(df_linkedin_core)

    print("\n🚨🚨 TOP SCAMS DETECTED IN UNLABELLED DATA 🚨🚨")
    linkedin_scan_results.filter(F.col("Final_Verdict") == "🚩 SCAM") \
        .orderBy(F.col("Final_Score").desc()) \
        .select("Final_Verdict", F.round("Final_Score", 2).alias("Danger_Score"), "job_title", "job_location") \
        .show(10, truncate=40)
        
    print("\n--- ✅ ALL OPERATIONS COMPLETE ---")
    spark.stop()

if __name__ == "__main__":
    run_hybrid_sniper()