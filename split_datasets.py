import os
import sys
import re
import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split

def read_excel(path):
    return pd.read_excel(path, engine="openpyxl")

def norm(s):
    s = str(s)
    s = s.replace("\u200b", "")
    s = s.replace("\xa0", " ")
    s = s.strip().lower()
    s = re.sub(r"[（）\(\)\[\]【】]", "", s)
    s = s.replace("‑", "-")
    s = s.replace("–", "-")
    s = s.replace("—", "-")
    s = s.replace("：", ":")
    s = s.replace("，", ",")
    s = s.replace("。", ".")
    s = s.replace("、", " ")
    s = re.sub(r"\s+", " ", s)
    return s

def build_name_index(df):
    return {norm(c): c for c in df.columns}

def find_col(name_index, candidates):
    for cand in candidates:
        nc = norm(cand)
        for k, v in name_index.items():
            if nc == k:
                return v
        for k, v in name_index.items():
            if nc in k:
                return v
    return None

def binarize_series(s):
    if s is None:
        return None
    if s.dtype == bool:
        return s.astype(int)
    try:
        x = pd.to_numeric(s, errors="coerce")
        if set(x.dropna().unique()).issubset({0, 1, 2}):
            return x.replace(2, 0).astype(int)
        return (x > 0).astype(int)
    except Exception:
        vals = s.astype(str).str.lower()
        return vals.isin(["yes", "y", "true", "positive"]).astype(int)

def split_and_write(data_path, out_prefix, test_size=0.3, seed=2025):
    df = read_excel(data_path)
    name_index = build_name_index(df)
    cand_death30 = ["30 天全因死亡（0/1）", "30天全因死亡", "30天死亡", "30天内死亡", "30 day death", "30-day death"]
    cand_overall = ["总生存死亡（0生存，1死亡）", "overall death", "overall_death"]
    death_col = find_col(name_index, cand_death30) or find_col(name_index, cand_overall)
    if death_col is None:
        raise RuntimeError(f"Cannot locate death label in {data_path}")
    y = binarize_series(df[death_col]).fillna(0).astype(int)
    idx = np.arange(len(df))
    train_idx, test_idx = train_test_split(idx, test_size=test_size, random_state=seed, stratify=y)
    dev_df = df.iloc[train_idx].reset_index(drop=True)
    val_df = df.iloc[test_idx].reset_index(drop=True)
    base_dir = os.path.dirname(data_path)
    dev_out = os.path.join(base_dir, f"{out_prefix}_dev.xlsx")
    val_out = os.path.join(base_dir, f"{out_prefix}_val.xlsx")
    dev_df.to_excel(dev_out, index=False)
    val_df.to_excel(val_out, index=False)
    return dev_out, val_out

def main():
    root = os.path.dirname(os.path.abspath(__file__))
    targets = []
    if len(sys.argv) >= 2:
        for p in sys.argv[1:]:
            targets.append(p)
    else:
        targets = [
            os.path.join(root, "dataset.xlsx"),
            os.path.join(root, "dataset_2.xlsx"),
            os.path.join(root, "dataset_3.xlsx"),
        ]
    for p in targets:
        base = os.path.basename(p)
        prefix = os.path.splitext(base)[0]
        split_and_write(p, prefix, 0.3, 2025)

if __name__ == "__main__":
    main()
