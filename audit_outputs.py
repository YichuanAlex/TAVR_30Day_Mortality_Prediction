import os
import json
import math
import pandas as pd
import numpy as np
import glob

def is_ascii(s):
    try:
        s.encode("ascii")
        return True
    except Exception:
        return False

def read_table(path):
    ext = os.path.splitext(path)[1].lower()
    if ext == ".xlsx":
        return pd.read_excel(path, engine="openpyxl")
    if ext == ".csv":
        return pd.read_csv(path)
    return None

def check_table(df):
    issues = []
    if df.isna().any().any():
        issues.append("contains NaN")
    for c in df.columns:
        col_name = str(c)
        s = pd.to_numeric(df[c], errors="coerce")
        n_valid = int(s.notna().sum())
        if n_valid == 0:
            continue
        lname = col_name.strip().lower()
        if lname in ["or", "odds ratio", "coefficient"]:
            continue
        if lname in ["95% ci", "ci", "confidence interval"]:
            continue
        if lname.startswith("p"):
            bad = ((s < 0) | (s > 1)).sum()
            if bad > 0:
                issues.append(f"P outside [0,1] in {c}: {int(bad)}")
            continue
        if lname == "auc" or lname == "c-index":
            bad = ((s < 0) | (s > 1)).sum()
            if bad > 0:
                issues.append(f"Metric outside [0,1] in {c}: {int(bad)}")
            continue
        if "rate" in lname:
            bad = ((s < 0) | (s > 1)).sum()
            if bad > 0:
                issues.append(f"Rate outside [0,1] in {c}: {int(bad)}")
            continue
        if n_valid < 10:
            continue
        q1 = s.quantile(0.25)
        q3 = s.quantile(0.75)
        iqr = q3 - q1
        if iqr == 0:
            continue
        low = q1 - 3 * iqr
        high = q3 + 3 * iqr
        extreme_mask = (s < low) | (s > high)
        if extreme_mask.sum() > 0:
            issues.append(f"extreme values in {c}: {int(extreme_mask.sum())}")
        if np.isinf(s).any():
            issues.append(f"infinite values in {c}")
    return issues

def check_json(path):
    issues = []
    try:
        data = json.load(open(path, "r", encoding="utf-8"))
    except Exception as e:
        issues.append(f"json parse error: {str(e)}")
        return issues
    def walk(x):
        if isinstance(x, dict):
            for k, v in x.items():
                walk(v)
        elif isinstance(x, list):
            for v in x:
                walk(v)
        elif isinstance(x, (int, float)):
            if math.isnan(x) or math.isinf(x):
                issues.append("json contains NaN or inf")
    walk(data)
    return issues

def audit_output_dir(dir_path, manifest_name):
    report = {"dir": dir_path, "manifest": "", "files": []}
    manifest_path = os.path.join(dir_path, manifest_name)
    if not os.path.exists(manifest_path):
        report["manifest"] = "missing"
        return report
    report["manifest"] = manifest_path
    try:
        manifest = json.load(open(manifest_path, "r", encoding="utf-8"))
    except Exception as e:
        report["files"].append({"path": manifest_path, "status": "error", "issues": [f"manifest parse error: {str(e)}"]})
        return report
    cap_dir = os.path.join(dir_path, "captions")
    for k, v in manifest.items():
        if not v:
            continue
        paths = []
        if isinstance(v, str):
            if "*" in v:
                base = v
                if not os.path.isabs(base):
                    base = os.path.join(dir_path, base)
                paths.extend(glob.glob(base))
            else:
                paths.append(v)
        for p in paths:
            item = {"key": k, "path": p, "status": "", "issues": []}
            if not os.path.isabs(p):
                p = os.path.join(dir_path, p)
                item["path"] = p
            if not os.path.exists(p):
                item["status"] = "missing"
                report["files"].append(item)
                continue
            if os.path.getsize(p) == 0:
                item["issues"].append("empty file")
            if not is_ascii(os.path.basename(p)):
                item["issues"].append("non-ASCII filename")
            ext = os.path.splitext(p)[1].lower()
            if ext in [".xlsx", ".csv"]:
                df = read_table(p)
                if df is None:
                    item["issues"].append("unreadable table")
                else:
                    item["issues"] += check_table(df)
            elif ext == ".json":
                item["issues"] += check_json(p)
            elif ext in [".png", ".jpg", ".jpeg"]:
                pass
            item["status"] = "ok" if len(item["issues"]) == 0 else "issues"
            report["files"].append(item)
            cap_file = os.path.join(cap_dir, f"caption_{os.path.basename(p)}.txt")
            cap_item = {"path": cap_file, "status": ""}
            if os.path.exists(cap_file) and os.path.getsize(cap_file) > 0:
                cap_item["status"] = "ok"
            else:
                cap_item["status"] = "missing"
            report["files"].append(cap_item)
    return report

def main():
    root = os.path.dirname(os.path.abspath(__file__))
    dirs = [
        ("output_1", "manifest_step1.json"),
        ("output_2", "manifest_step2.json"),
        ("output_3", "manifest_step3.json"),
    ]
    reports = []
    for d, m in dirs:
        reports.append(audit_output_dir(os.path.join(root, d), m))
    out = os.path.join(root, "audit_report.json")
    with open(out, "w", encoding="utf-8") as f:
        json.dump(reports, f, ensure_ascii=False, indent=2)
    print(out)

if __name__ == "__main__":
    main()
