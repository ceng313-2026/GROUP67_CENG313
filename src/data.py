# Veri isleme fonksiyonlari

import pandas as pd
import os

TARGET_COLUMNS = {"Tg", "FFV", "Tc", "Density", "Rg"}

def load_data(data_path="data/train.csv"):
    """Belirtilen yoldaki CSV dosyasını okur."""
    if os.path.exists(data_path):
        df = pd.read_csv(data_path)
        print(f"Veri başarıyla yüklendi! Boyut: {df.shape}")
        return df
    else:
        print(f"Hata: {data_path} dosyası bulunamadı.")
        return None

def preprocess_data(df):
    """
    Impute missing numerical input features using their medians.

    Missing target labels are preserved because they represent
    unavailable measurements, not missing input features.
    """
    df_processed = df.copy()

    numeric_cols = df_processed.select_dtypes(
        include="number"
    ).columns

    for col in numeric_cols:
        if col != "id" and col not in TARGET_COLUMNS:
            median_value = df_processed[col].median()

            if pd.notna(median_value):
                df_processed[col] = df_processed[col].fillna(median_value)

    print(
        "Preprocessing completed. "
        "Missing target labels have been preserved."
    )

    return df_processed
