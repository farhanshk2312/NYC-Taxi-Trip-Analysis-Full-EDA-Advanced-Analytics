# nyc_taxi_pipeline.py

import os
import glob
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# ----------------------------
# PATH CONFIGURATION
# ----------------------------
DATA_FOLDER = r"D:\Projects\Profile\7. NYC Taxi Demand\NYC_data"  # Change as needed

# ----------------------------
# Load parquet files
# ----------------------------
def load_parquet_files(folder_path):
    parquet_files = glob.glob(os.path.join(folder_path, "*.parquet"))
    if not parquet_files:
        raise FileNotFoundError(f"No .parquet files found in {folder_path}")
    df_list = [pd.read_parquet(file) for file in parquet_files]
    df = pd.concat(df_list, ignore_index=True)
    print(f"✅ Loaded {len(parquet_files)} files with {len(df):,} rows")
    return df

# ----------------------------
# Feature Engineering
# ----------------------------
def feature_engineering(df):
    # Trip duration in minutes
    df['trip_duration_min'] = (
        df['tpep_dropoff_datetime'] - df['tpep_pickup_datetime']
    ).dt.total_seconds() / 60

    # Fare per mile
    df['fare_per_mile'] = df['fare_amount'] / df['trip_distance'].replace(0, np.nan)

    # Hour & Day features
    df['pickup_hour'] = df['tpep_pickup_datetime'].dt.hour
    df['pickup_day'] = df['tpep_pickup_datetime'].dt.day_name()

    # Payment mapping
    payment_map = {
        1: "Credit Card", 2: "Cash", 3: "No Charge",
        4: "Dispute", 5: "Unknown", 6: "Voided"
    }
    if 'payment_type' in df.columns:
        df['payment_type_label'] = df['payment_type'].map(payment_map)

    return df

# ----------------------------
# EDA + Analytics
# ----------------------------
def eda_pipeline(df):
    print("\n--- Dataset Overview ---")
    print(df.info())
    print("\nMissing values:\n", df.isna().sum())

    # ---------------- Financial Insights ----------------
    print("\n--- Financial Insights ---")
    print("Fare Distribution Summary:\n", df['fare_amount'].describe())
    print("Extra charges (MTA, surcharge, congestion):")
    for col in ['mta_tax', 'improvement_surcharge', 'congestion_surcharge']:
        if col in df.columns:
            print(f"{col}: mean={df[col].mean():.2f}, unique={df[col].unique()}")

    # ---------------- Payment Behavior ----------------
    if 'payment_type_label' in df.columns:
        print("\nPayment Behavior:\n", df['payment_type_label'].value_counts())

    # ---------------- Spatial Analysis ----------------
    if 'PULocationID' in df.columns and 'DOLocationID' in df.columns:
        print("\n--- Spatial Analysis ---")
        top_pickups = df['PULocationID'].value_counts().head(5)
        top_dropoffs = df['DOLocationID'].value_counts().head(5)
        print("Top Pickup Zones:\n", top_pickups)
        print("Top Dropoff Zones:\n", top_dropoffs)
        od_matrix = pd.crosstab(df['PULocationID'], df['DOLocationID'])
        print("OD Matrix Shape:", od_matrix.shape)

    # ---------------- Outlier & Anomaly Detection ----------------
    print("\n--- Outlier Detection ---")
    neg_fares = df[df['fare_amount'] < 0]
    zero_dist = df[(df['trip_distance'] == 0) & (df['fare_amount'] > 0)]
    long_trips = df[df['trip_duration_min'] > 300]
    print(f"Negative fares: {len(neg_fares)} | Zero-distance fares: {len(zero_dist)} | Long trips (>5 hrs): {len(long_trips)}")

    # ---------------- Correlations & Key Drivers ----------------
    num_cols = df.select_dtypes(include=np.number).columns
    corr = df[num_cols].corr()
    print("\n--- Correlation with fare_amount ---")
    print(corr['fare_amount'].sort_values(ascending=False).head(10))

    plt.figure(figsize=(8,6))
    sns.heatmap(corr, cmap="coolwarm", annot=False)
    plt.title("Correlation Heatmap")
    plt.show()

    # ---------------- Trend Analysis ----------------
    df['pickup_date'] = df['tpep_pickup_datetime'].dt.date
    daily_trips = df.groupby('pickup_date').size()
    plt.figure(figsize=(12,6))
    daily_trips.plot(title="Daily Trips Trend")
    plt.ylabel("Number of Trips")
    plt.show()

    return df

# ----------------------------
# Main Execution
# ----------------------------
if __name__ == "__main__":
    df = load_parquet_files(DATA_FOLDER)
    df = feature_engineering(df)
    df = eda_pipeline(df)

    # Save processed file
    output_file = os.path.join(DATA_FOLDER, "taxi_data_processed.parquet")
    df.to_parquet(output_file, index=False)
    print(f"\n✅ Processed data saved to {output_file}")
