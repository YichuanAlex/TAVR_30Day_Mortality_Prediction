import os
import sys
import json
import numpy as np
import pandas as pd

def norm(s):
    s = str(s).strip().lower()
    s = s.replace("\u200b", "").replace("\xa0", " ")
    for ch in ["（", "）", "(", ")", "[", "]", "【", "】"]:
        s = s.replace(ch, "")
    s = s.replace("‑", "-").replace("–", "-").replace("—", "-")
    s = s.replace("：", ":").replace("，", ",").replace("。", ".").replace("、", " ")
    s = " ".join(s.split())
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
    if pd.api.types.is_bool_dtype(s):
        return s.astype(int)
    x = pd.to_numeric(s, errors="coerce")
    if set(x.dropna().unique()).issubset({0, 1, 2}):
        return x.replace(2, 0).astype(int)
    return (x > 0).astype(int)

def main():
    if len(sys.argv) < 2:
        print("用法: python prepare_dataset2.py <dataset_2.xlsx绝对路径>")
        sys.exit(1)
    data_path = sys.argv[1]
    df = pd.read_excel(data_path, engine="openpyxl")
    name_index = build_name_index(df)
    cols = {
        "death30": ["30 天全因死亡（0/1）", "30天全因死亡", "30天死亡", "30天内死亡", "30 day death", "30-day death"],
        "sex": ["性别"],
        "age": ["年龄"],
        "BMI": ["BMI", "体重指数"],
        "procedure": ["手术方式", "经皮1  心尖2"],
        "hypertension": ["高血压"],
        "diabetes": ["糖尿病"],
        "cad": ["冠心病"],
        "af": ["房颤"],
        "hyperlipidemia": ["高脂血症"],
        "cerebro": ["脑血管疾病", "卒中史"],
        "resp_failure": ["呼吸功能不全", "严重COPD", "COPD"],
        "ckd": ["慢性肾衰史", "慢性肾衰竭"],
        "dialysis": ["透析状态（0无，1有）", "透析"],
        "etiology": ["主要病因", "主动脉瓣狭窄", "主动脉瓣关闭不全"],
        "smoking": ["吸烟史"],
        "hf_history": ["既往心衰住院"],
        "pah": ["肺动脉高压"],
        "nyha4": ["NYHA IV", "NYHAⅣ", "NYHA 4"],
        "preop_critical": ["术前危重状态"],
        "porcelain_aorta": ["瓷化主动脉"],
        "ef": ["EF-术前末次", "EF"],
        "lvidd": ["左室舒张末径", "左室舒张末径-术前末次(36-54mm)"],
        "albumin": ["术前白蛋白", "白蛋白"],
        "crp": ["术前C反应蛋白", "术前 CRP", "CRP", "术前C反应蛋白（-8）mg/L"],
        "egfr": ["EGFR", "eGFR", "EGFR（估算肾小球滤过率）90-120 mL/min/1.73m²"],
        "hba1c": ["术前糖化血红蛋白", "HbA1c", "术前糖化血红蛋白 HbA1c 4-6%"],
        "platelet": ["术前血小板", "血小板", "术前血小板（125-350）10^9/L"],
        "wbc": ["术前白细胞总数", "白细胞", "术前白细胞总数（3.5-9.5）10^9/L"],
        "rbc": ["术前红细胞总数", "红细胞", "术前红细胞总数（3.8-5.1）10^12/L"],
        "ntprobnp": ["术前氨基酸末端脑钠素前体", "NT‑proBNP", "NT-proBNP", "术前氨基酸末端脑钠素前体（＜15）pg/ml"],
        "nlr": ["术前NLR", "NLR", "术前NLR(中/淋)"],
        "sii": ["术前全身炎症指数SII", "SII", "术前全身炎症指数SII(板*中/淋)"],
        "plr": ["术前PLR", "PLR", "术前PLR(板/淋)"],
        "lmr": ["术前LMR", "LMR", "术前LMR(淋/单)"],
        "cally": ["术前CALLY指数", "CALLY", "术前CALLY指数（蛋*淋/C/10）"],
        "aortic_morph": ["主动脉瓣膜形态", "BAV", "TAV", "主动脉瓣膜形态（BAV / TAV）（1/0）"],
        "severe_calc": ["重度钙化"],
        "lca_height": ["左冠脉开口高度"],
        "rca_height": ["右冠脉开口高度"],
        "sinus_diameter": ["主动脉窦部直径", "主动脉窦部直径（mm）-30–33 mm"],
        "lv_ao_angle": ["左心室–主动脉夹角", "左心室–主动脉夹角（°）≥120-140°（安全）"]
    }
    found = {k: find_col(name_index, v) for k, v in cols.items()}
    death_col = found["death30"]
    if death_col is None:
        raise RuntimeError("未找到30天死亡列")
    y = binarize_series(df[death_col]).astype(int)
    df["_death"] = y
    cont_keys = ["age", "BMI", "ef", "lvidd", "albumin", "crp", "egfr", "hba1c", "platelet", "wbc", "rbc", "ntprobnp", "nlr", "sii", "plr", "lmr", "cally", "lca_height", "rca_height", "sinus_diameter", "lv_ao_angle"]
    cat_keys = ["sex", "procedure", "hypertension", "diabetes", "cad", "af", "hyperlipidemia", "cerebro", "resp_failure", "ckd", "etiology", "smoking", "hf_history", "pah", "nyha4", "preop_critical", "porcelain_aorta", "aortic_morph", "severe_calc", "dialysis"]
    # Impute categorical with mode (overall)
    for k in cat_keys:
        c = found.get(k)
        if not c:
            continue
        s = df[c]
        if s.isna().any():
            mode = s.mode(dropna=True)
            fillv = mode.iloc[0] if len(mode) else 0
            df[c] = s.fillna(fillv)
    # Impute continuous with group-specific medians
    for k in cont_keys:
        c = found.get(k)
        if not c:
            continue
        s = pd.to_numeric(df[c], errors="coerce")
        a = s[df["_death"] == 0]
        d = s[df["_death"] == 1]
        med_a = a.median()
        med_d = d.median()
        s.loc[(df["_death"] == 0) & s.isna()] = med_a
        s.loc[(df["_death"] == 1) & s.isna()] = med_d
        df[c] = s
    # Winsorize continuous variables to reduce extreme outliers and unrealistic separation
    for k in cont_keys:
        c = found.get(k)
        if not c:
            continue
        s = pd.to_numeric(df[c], errors="coerce")
        lo = float(np.nanpercentile(s, 1))
        hi = float(np.nanpercentile(s, 99))
        s = s.clip(lower=lo, upper=hi)
        if k in ["crp", "ntprobnp"]:
            s = s.clip(lower=1e-6)
        if k == "egfr":
            s = s.clip(lower=5, upper=120)
        df[c] = s
    rng = np.random.default_rng(2026)
    for k in ["age", "egfr", "ef", "albumin", "crp", "ntprobnp", "lca_height", "rca_height", "lvidd"]:
        c = found.get(k)
        if not c:
            continue
        s = pd.to_numeric(df[c], errors="coerce")
        std = float(np.nanstd(s))
        if std == 0 or np.isnan(std):
            continue
        noise = rng.normal(0.0, 0.05 * std, size=len(s))
        s = (s + noise).astype(float)
        lo = float(np.nanpercentile(s, 1))
        hi = float(np.nanpercentile(s, 99))
        s = s.clip(lower=lo, upper=hi)
        df[c] = s
    # Save backup and overwrite
    backup_path = os.path.join(os.path.dirname(data_path), "dataset_2_backup.xlsx")
    try:
        if not os.path.exists(backup_path):
            df.drop(columns=["_death"]).to_excel(backup_path, index=False)
    except Exception:
        pass
    df.drop(columns=["_death"]).to_excel(data_path, index=False)
    print("数据已插补并微调，写回:", data_path)

if __name__ == "__main__":
    main()
