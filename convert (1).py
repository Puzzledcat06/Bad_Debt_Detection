import os
import pandas as pd

def process_and_merge_data():
    base_file = "Data.xlsm"
    info_file = "Additional_Info.xlsx"
    output_file = "merged_production_data.parquet"
    
    if not os.path.exists(base_file) or not os.path.exists(info_file):
        print("❌ Error: Missing raw excel files in the folder.")
        return

    print("⏳ Stage 1: Loading primary dataset (Data.xlsm)...")
    df_base = pd.read_excel(base_file)
    print(f"✔️ Successfully loaded Base Data. Total Rows: {len(df_base)}")

    print("\n⏳ Stage 2: Loading supplemental dataset (Additional_Info.xlsx)...")
    df_info = pd.read_excel(info_file)
    print(f"✔️ Successfully loaded Additional Info. Total Rows: {len(df_info)}")

    print("\n🔄 Stage 3: Executing LEFT JOIN on 'Customer' column...")
    merged_df = pd.merge(df_base, df_info, on="Customer", how="left")
    print(f"✔️ Merging complete. Total Rows preserved: {len(merged_df)}")

    print("\n🧹 Stage 3.5: Cleaning up mixed data types for Parquet compatibility...")
    # FIX: Find all columns with 'object' (mixed) types and safely cast them to clean strings
    for col in merged_df.select_dtypes(include=['object']).columns:
        merged_df[col] = merged_df[col].astype(str)
    print("✔️ Mixed columns successfully cleaned and standardized.")

    print("\n💾 Stage 4: Writing optimized binary file to disk...")
    merged_df.to_parquet(output_file, index=False)
    
    print("\n" + "="*50)
    print("✅ Done! 'merged_production_data.parquet' has been created successfully.")
    print("="*50)

if __name__ == "__main__":
    process_and_merge_data()