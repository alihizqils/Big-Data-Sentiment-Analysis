from pyspark.sql import SparkSession
from pyspark.sql.functions import col, lower, regexp_replace, when
from pyspark.sql.types import StructType, StructField, StringType, DoubleType
from pyspark.ml.feature import Tokenizer, HashingTF, IDF
from pyspark.ml.classification import LogisticRegression
from pyspark.ml.evaluation import BinaryClassificationEvaluator
from pyspark.ml import Pipeline
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd

# ==========================================
# TAHAP 1: PENGUMPULAN & PREPROCESSING DATA
# ==========================================
print("Menginisialisasi Spark Session untuk dataset Electronics...")

# Alokasi memori disesuaikan untuk menangani dataset 11.2 GB
spark = SparkSession.builder \
    .appName("AmazonElectronicsSentimentAnalysis") \
    .config("spark.driver.memory", "10g") \
    .config("spark.executor.memory", "10g") \
    .config("spark.memory.offHeap.enabled", "true") \
    .config("spark.memory.offHeap.size", "2g") \
    .getOrCreate()

# Definisi skema secara eksplisit untuk mencegah error schema inference
custom_schema = StructType([
    StructField("reviewText", StringType(), True),
    StructField("overall", DoubleType(), True)
])

file_path = "Electronics.json"
print(f"Membaca file {file_path} dengan skema khusus...")
df = spark.read.schema(custom_schema).json(file_path)

print("Memulai proses Data Preprocessing...")
df_clean = df.dropna()

# Case folding dan text cleansing menggunakan Regex
df_clean = df_clean.withColumn("clean_text", lower(col("reviewText")))
df_clean = df_clean.withColumn("clean_text", regexp_replace(col("clean_text"), "[^a-zA-Z\\s]", ""))

# Penghapusan rating netral (3) dan pelabelan biner
df_filtered = df_clean.filter(col("overall") != 3.0)
df_final = df_filtered.withColumn("label", when(col("overall") > 3.0, 1).otherwise(0))

# ==========================================
# TAHAP 2: PEMBUATAN MODEL AI (MACHINE LEARNING)
# ==========================================
print("\nMemasuki Tahap 2: Pembuatan Model AI...")

# Sampling data untuk efisiensi waktu komputasi lokal
df_sample = df_final.sample(withReplacement=False, fraction=0.05, seed=42)

# Pembagian proporsi dataset latih dan dataset uji (80:20)
train_data, test_data = df_sample.randomSplit([0.8, 0.2], seed=42)
print("Data berhasil dipisah menjadi Data Latih dan Data Uji.")

# Tahapan Pipeline NLP (Ekstraksi Fitur TF-IDF)
tokenizer = Tokenizer(inputCol="clean_text", outputCol="words")
hashingTF = HashingTF(inputCol=tokenizer.getOutputCol(), outputCol="rawFeatures", numFeatures=10000)
idf = IDF(inputCol=hashingTF.getOutputCol(), outputCol="features")

# Inisialisasi model Logistic Regression
lr = LogisticRegression(featuresCol="features", labelCol="label", maxIter=10)

# Penggabungan transformer dan estimator ke dalam Pipeline
pipeline = Pipeline(stages=[tokenizer, hashingTF, idf, lr])

print("Sedang melatih model AI... (Ini mungkin memakan waktu beberapa menit)")
model = pipeline.fit(train_data)
print("Pelatihan model selesai!")

# Prediksi menggunakan data uji
predictions = model.transform(test_data)
print("\nHasil Prediksi Sentimen:")
predictions.select("clean_text", "label", "prediction", "probability").show(5, truncate=False)

# Evaluasi tingkat akurasi model
evaluator = BinaryClassificationEvaluator(labelCol="label", rawPredictionCol="rawPrediction", metricName="areaUnderROC")
accuracy = evaluator.evaluate(predictions)
print(f"\n========================================")
print(f"Akurasi Model (Area Under ROC): {accuracy:.4f}")
print(f"========================================")

# ==========================================
# TAHAP 3: ANALISIS DAN VISUALISASI
# ==========================================
print("\nMemasuki Tahap 3: Analisis dan Visualisasi...")
print("Menghitung metrik Confusion Matrix...")

# Kalkulasi komponen Confusion Matrix
tp = predictions.filter((col("label") == 1) & (col("prediction") == 1.0)).count()
tn = predictions.filter((col("label") == 0) & (col("prediction") == 0.0)).count()
fp = predictions.filter((col("label") == 0) & (col("prediction") == 1.0)).count()
fn = predictions.filter((col("label") == 1) & (col("prediction") == 0.0)).count()

# Pembuatan DataFrame Pandas untuk keperluan mapping Matplotlib
cm_data = [[tn, fp], 
           [fn, tp]]
cm_df = pd.DataFrame(cm_data, 
                     index=['Aktual Negatif (0)', 'Aktual Positif (1)'], 
                     columns=['Prediksi Negatif (0)', 'Prediksi Positif (1)'])

# Pembuatan visualisasi Heatmap
plt.figure(figsize=(8, 6))
sns.heatmap(cm_df, annot=True, fmt="d", cmap="Blues", cbar=False)
plt.title(f"Confusion Matrix Analisis Sentimen\nAkurasi (AUC): {accuracy:.4f}", pad=20, fontsize=14)
plt.ylabel('Sentimen Aktual (Sebenarnya)', fontsize=12)
plt.xlabel('Sentimen Prediksi (Tebakan Model)', fontsize=12)

print("Menampilkan grafik visualisasi.")
plt.tight_layout()
plt.show()