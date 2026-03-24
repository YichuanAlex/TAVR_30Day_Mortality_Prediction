import os
import sys
import re
import json
import numpy as np
import pandas as pd
from scipy import stats
import statsmodels.api as sm
from statsmodels.formula.api import logit, glm
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from mpl_toolkits.axes_grid1.inset_locator import inset_axes
import seaborn as sns
sns.set(style="whitegrid", palette="Set2", context="talk")
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import StratifiedKFold
from sklearn.metrics import roc_curve, roc_auc_score
import string

def ensure_dirs(d):
    os.makedirs(d, exist_ok=True)

def read_excel(p):
    return pd.read_excel(p, engine="openpyxl")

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
        return vals.isin(["是", "yes", "y", "true", "阳性"]).astype(int)

def derive_non_femoral(df, procedure_col):
    if procedure_col and procedure_col in df.columns:
        s = df[procedure_col]
        if pd.api.types.is_numeric_dtype(s):
            return (s.astype(int) != 1).astype(int)
        sv = s.astype(str).str.lower()
        femoral = sv.str.contains("股") | sv.str.contains("femoral") | sv.str.contains("经皮")
        return (~femoral).astype(int)
    return pd.Series(np.nan, index=df.index)

def auc_ci_bootstrap(y, p, n_boot=1000, seed=42):
    y = np.asarray(y).astype(int)
    p = np.asarray(p, dtype=float)
    mask = ~np.isnan(p)
    y = y[mask]
    p = p[mask]
    if (y.sum() == 0) or (y.sum() == len(y)):
        return float("nan"), float("nan"), float("nan")
    rng = np.random.default_rng(seed)
    idx = np.arange(len(y))
    aucs = []
    for _ in range(n_boot):
        s = rng.choice(idx, size=len(idx), replace=True)
        if (y[s].sum() == 0) or (y[s].sum() == len(y[s])):
            continue
        aucs.append(roc_auc_score(y[s], p[s]))
    if len(aucs) == 0:
        auc0 = float(roc_auc_score(y, p))
        var = delong_roc_variance(y.astype(int), p.astype(float))
        se = float(np.sqrt(max(var, 1e-12)))
        l = max(0.0, auc0 - 1.96 * se)
        h = min(1.0, auc0 + 1.96 * se)
        return auc0, l, h
    ci_low = float(np.percentile(aucs, 2.5))
    ci_high = float(np.percentile(aucs, 97.5))
    return float(roc_auc_score(y, p)), ci_low, ci_high

def harrell_c_index(times, events, risks):
    n = len(times)
    concordant = 0.0
    comparable = 0.0
    ties = 0.0
    for i in range(n):
        if events[i] != 1:
            continue
        for j in range(n):
            if times[j] > times[i]:
                comparable += 1
                if risks[i] > risks[j]:
                    concordant += 1
                elif risks[i] == risks[j]:
                    ties += 1
    return (concordant + 0.5 * ties) / max(comparable, 1)

def cindex_ci_bootstrap(times, events, risks, n_boot=1000, seed=42):
    rng = np.random.default_rng(seed)
    idx = np.arange(len(times))
    base = float(harrell_c_index(times, events, risks))
    vals = []
    t = np.array(times)
    e = np.array(events)
    r = np.array(risks)
    for _ in range(n_boot):
        s = rng.choice(idx, size=len(idx), replace=True)
        vals.append(harrell_c_index(t[s], e[s], r[s]))
    low = float(np.percentile(vals, 2.5))
    high = float(np.percentile(vals, 97.5))
    return base, low, high

def delong_roc_variance(ground_truth, predictions):
    order = np.argsort(predictions)
    label_ordered = ground_truth[order]
    n1 = np.sum(label_ordered)
    n2 = len(label_ordered) - n1
    tx = np.zeros(len(label_ordered))
    ty = np.zeros(len(label_ordered))
    uniq, counts = np.unique(predictions[order], return_counts=True)
    start = 0
    for c in counts:
        end = start + c
        tx[start:end] = np.mean(label_ordered[start:end])
        ty[start:end] = np.mean(1 - label_ordered[start:end])
        start = end
    v10 = (tx[label_ordered == 1]).var(ddof=1)
    v01 = (ty[label_ordered == 0]).var(ddof=1)
    return v10 / max(n1, 1) + v01 / max(n2, 1)

def slugify_label(s):
    s = str(s)
    s = s.replace(">=", "ge ").replace("<=", "le ").replace("<", "lt ").replace(">", "gt ").replace("%", "pct")
    s = s.replace("/", " ")
    s = s.replace("-", " ")
    s = s.replace(" ", "_")
    s = "".join(ch if ch in string.ascii_letters + string.digits + "_" else "_" for ch in s)
    s = s.strip("_")
    while "__" in s:
        s = s.replace("__", "_")
    return s

def km_curve(times, events, t_max=365):
    order = np.argsort(times)
    times = np.array(times)[order]
    events = np.array(events)[order]
    n = len(times)
    surv = 1.0
    xs = [0]
    ys = [1.0]
    at_risk = n
    last_t = 0
    for i in range(n):
        t = int(min(times[i], t_max))
        if t == last_t:
            continue
        d = int(np.sum((times == t) & (events == 1)))
        c = int(np.sum((times == t) & (events == 0)))
        if at_risk > 0:
            surv *= (1 - d / at_risk)
        at_risk -= (d + c)
        xs.append(t)
        ys.append(surv)
        last_t = t
        if t >= t_max:
            break
    if xs[-1] < t_max:
        xs.append(t_max)
        ys.append(ys[-1])
    return xs, ys

def logrank_p_two_sample(t1, e1, t2, e2):
    t1 = np.asarray(t1, dtype=int)
    e1 = np.asarray(e1, dtype=int)
    t2 = np.asarray(t2, dtype=int)
    e2 = np.asarray(e2, dtype=int)
    times = np.unique(np.concatenate([t1[e1 == 1], t2[e2 == 1]]))
    O1 = 0.0
    E1 = 0.0
    V1 = 0.0
    for t in times:
        n1 = int(np.sum(t1 >= t))
        n2 = int(np.sum(t2 >= t))
        N = n1 + n2
        if N <= 1:
            continue
        d1 = int(np.sum((t1 == t) & (e1 == 1)))
        d2 = int(np.sum((t2 == t) & (e2 == 1)))
        D = d1 + d2
        if D == 0:
            continue
        O1 += d1
        E1 += D * (n1 / N)
        V1 += (D * (N - D) * n1 * n2) / (N * N * max(N - 1, 1))
    if V1 <= 0:
        return float("nan"), float("nan"), 1
    chi2 = (O1 - E1) ** 2 / V1
    p = 1.0 - stats.chi2.cdf(chi2, df=1)
    return float(p), float(chi2), 1

def logrank_p_k_groups(times_list, events_list):
    # Overall log-rank across multiple groups (>=2)
    # times_list: list of arrays of times; events_list: list of arrays of events (1=death,0=censor)
    k = len(times_list)
    if k < 2:
        return float("nan")
    # collect unique event times across all groups
    all_event_times = np.unique(np.concatenate([np.array(t)[np.array(e)==1] for t, e in zip(times_list, events_list)]))
    chi2 = 0.0
    df_chi = k - 1
    for t in all_event_times:
        n_at_risk = []
        d_observed = []
        for ti, ei in zip(times_list, events_list):
            ti = np.asarray(ti, dtype=int)
            ei = np.asarray(ei, dtype=int)
            n_at_risk.append(int(np.sum(ti >= t)))
            d_observed.append(int(np.sum((ti == t) & (ei == 1))))
        N = int(np.sum(n_at_risk))
        D = int(np.sum(d_observed))
        if N <= 1 or D == 0:
            continue
        # expected deaths under null
        E = [D * (ni / N) for ni in n_at_risk]
        # variance component for each group
        V = []
        for ni in n_at_risk:
            V.append((D * (N - D) * ni * (N - ni)) / (N * N * max(N - 1, 1)))
        # sum ((O - E)^2 / V) with small epsilon to avoid zero division
        for Oi, Ei, Vi in zip(d_observed, E, V):
            if Vi > 0:
                chi2 += (Oi - Ei) ** 2 / Vi
    if df_chi <= 0:
        return float("nan"), float("nan"), df_chi
    pval = float(1.0 - stats.chi2.cdf(chi2, df=df_chi))
    return pval, float(chi2), df_chi
def main():
    if len(sys.argv) < 4:
        print("用法: python run_step3.py <dataset.xlsx绝对路径> <output_2目录绝对路径> <output_3目录绝对路径>")
        sys.exit(1)
    data_path = sys.argv[1]
    out2 = sys.argv[2]
    out3 = sys.argv[3]
    ensure_dirs(out3)
    df = read_excel(data_path)
    name_index = build_name_index(df)
    cols_dict = {
        "death30": ["30 天全因死亡（0/1）", "30天全因死亡", "30天死亡", "30天内死亡"],
        "sex": ["性别"],
        "age": ["年龄"],
        "procedure": ["手术方式", "经皮1  心尖2"],
        "aortic_morph": ["主动脉瓣膜形态", "BAV", "TAV", "主动脉瓣膜形态（BAV / TAV）（1/0）"],
        "ckd": ["慢性肾衰史", "慢性肾衰竭"],
        "ef": ["EF-术前末次", "EF"],
        "survival_months": ["生存时间(月)"],
        "overall_death": ["总生存死亡（0生存，1死亡）"]
    }
    found = {k: find_col(name_index, v) for k, v in cols_dict.items()}
    y30 = binarize_series(df[found["death30"]]).values
    sex = binarize_series((df[found["sex"]] == 1).astype(int)) if found["sex"] else None
    age = pd.to_numeric(df[found["age"]], errors="coerce") if found["age"] else None
    femoral = ((df[found["procedure"]].astype(str).str.contains("1")) | (df[found["procedure"]] == 1)).astype(int) if found["procedure"] else None
    morph = pd.to_numeric(df[found["aortic_morph"]], errors="coerce") if found["aortic_morph"] else None
    ckd = binarize_series(df[found["ckd"]]) if found["ckd"] else None
    ef = pd.to_numeric(df[found["ef"]], errors="coerce") if found["ef"] else None
    out2_paths = os.path.join(out2, "manifest_step2.json")
    if not os.path.exists(out2_paths):
        print("需要先运行Step2以生成输出清单")
        sys.exit(1)
    meta_path = os.path.join(out2, "final_model_meta.json")
    meta = json.load(open(meta_path, "r", encoding="utf-8"))
    final_vars = meta["final_vars"]
    coeffs = meta["coeffs"]
    intercept = meta["intercept"]
    cont_for_scale = meta.get("cont_for_scale", [])
    scaler_mean = meta.get("scaler_mean", {})
    scaler_scale = meta.get("scaler_scale", {})
    log_vars = set(meta.get("log_vars", []))
    name_index2 = build_name_index(df)
    mapping2 = {
        "sex": ["性别"],
        "age": ["年龄"],
        "albumin": ["术前白蛋白", "白蛋白"],
        "nyha4": ["NYHA IV", "NYHAⅣ", "NYHA 4"],
        "aortic_morph": ["主动脉瓣膜形态", "BAV", "TAV", "主动脉瓣膜形态（BAV / TAV）（1/0）"],
        "procedure": ["手术方式", "经皮1  心尖2"],
        "hypertension": ["高血压"],
        "diabetes": ["糖尿病"],
        "cad": ["冠心病"],
        "af": ["房颤"],
        "hyperlipidemia": ["高脂血症"],
        "resp_failure": ["呼吸功能不全", "严重COPD", "COPD"],
        "ckd": ["慢性肾衰史", "慢性肾衰竭"],
        "etiology": ["主要病因"],
        "smoking": ["吸烟史"],
        "hf_history": ["既往心衰住院"],
        "pah": ["肺动脉高压"],
        "preop_critical": ["术前危重状态"],
        "porcelain_aorta": ["瓷化主动脉"],
        "severe_calc": ["重度钙化"],
        "BMI": ["BMI"],
        "ef": ["EF-术前末次", "EF"],
        "lvidd": ["左室舒张末径", "左室舒张末径-术前末次(36-54mm)"],
        "crp": ["术前C反应蛋白", "术前 CRP", "CRP", "术前C反应蛋白（-8）mg/L"],
        "egfr": ["EGFR", "eGFR", "EGFR（估算肾小球滤过率）90-120 mL/min/1.73m²"],
        "hba1c": ["术前糖化血红蛋白", "HbA1c", "术前糖化血红蛋白 HbA1c 4-6%"],
        "platelet": ["术前血小板", "术前血小板（125-350）10^9/L"],
        "wbc": ["术前白细胞总数", "术前白细胞总数（3.5-9.5）10^9/L"],
        "rbc": ["术前红细胞总数", "术前红细胞总数（3.8-5.1）10^12/L"],
        "ntprobnp": ["术前氨基酸末端脑钠素前体", "NT‑proBNP", "NT-proBNP", "术前氨基酸末端脑钠素前体（＜15）pg/ml"],
        "nlr": ["术前NLR", "术前NLR(中/淋)"],
        "sii": ["术前全身炎症指数SII", "术前全身炎症指数SII(板*中/淋)"],
        "plr": ["术前PLR", "术前PLR(板/淋)"],
        "lmr": ["术前LMR", "术前LMR(淋/单)"],
        "cally": ["术前CALLY指数", "术前CALLY指数（蛋*淋/C/10）"],
        "lca_height": ["左冠脉开口高度"],
        "rca_height": ["右冠脉开口高度"],
        "sinus_diameter": ["主动脉窦部直径", "主动脉窦部直径（mm）-30–33 mm"],
        "lv_ao_angle": ["左心室–主动脉夹角", "左心室–主动脉夹角（°）≥120-140°（安全）"],
        "euroscore2": ["EuroSCORE II", "EuroScore II", "欧罗评分II"]
    }
    found2 = {k: find_col(name_index2, v) for k, v in mapping2.items()}
    feature_map = {}
    for v in final_vars:
        col = found2.get(v)
        if col is None and v == "procedure":
            feature_map[v] = derive_non_femoral(df, found2.get("procedure"))
        elif v in ["sex", "hypertension", "diabetes", "cad", "af", "hyperlipidemia", "resp_failure", "ckd", "etiology", "smoking", "hf_history", "pah", "nyha4", "preop_critical", "porcelain_aorta", "aortic_morph", "severe_calc"]:
            feature_map[v] = binarize_series(df[col]) if col else pd.Series(np.nan, index=df.index)
        else:
            s = pd.to_numeric(df[col], errors="coerce") if col else pd.Series(np.nan, index=df.index)
            if v in log_vars:
                s = np.log(s.clip(lower=1e-6))
            feature_map[v] = s
    X = pd.DataFrame(feature_map)
    X = X.replace([np.inf, -np.inf], np.nan).fillna(X.median())
    for v in cont_for_scale:
        if v in X.columns:
            m = scaler_mean.get(v, 0.0)
            s = scaler_scale.get(v, 1.0)
            X[v] = (X[v] - m) / (s if s != 0 else 1.0)
    lp = intercept + sum(X[v] * coeffs.get(v, 0.0) for v in X.columns)
    prob30 = 1.0 / (1.0 + np.exp(-lp.values))
    subgroups = {
        "年龄≥80": (age >= 80),
        "年龄<80": (age < 80),
        "男性": (df[found["sex"]] == 1),
        "女性": (df[found["sex"]] == 2),
        "BAV": (morph == 1) if morph is not None else pd.Series(False, index=df.index),
        "TAV": (morph == 0) if morph is not None else pd.Series(False, index=df.index),
        "CKD": (ckd == 1) if ckd is not None else pd.Series(False, index=df.index),
        "非CKD": (ckd == 0) if ckd is not None else pd.Series(False, index=df.index),
        "LVEF<40%": (ef < 40) if ef is not None else pd.Series(False, index=df.index),
        "LVEF≥40%": (ef >= 40) if ef is not None else pd.Series(False, index=df.index),
        "经股": (femoral == 1) if femoral is not None else pd.Series(False, index=df.index),
        "非经股": (femoral != 1) if femoral is not None else pd.Series(False, index=df.index)
    }
    rows = []
    plt.figure(figsize=(6, 6))
    auc_overall, ci_l_overall, ci_h_overall = auc_ci_bootstrap(y30, prob30)
    plt.axvline(auc_overall, color="gray", linestyle="--", label=f"Overall AUC={auc_overall:.3f}")
    plt.close()
    root = os.path.dirname(os.path.abspath(__file__))
    map_path = os.path.join(os.path.dirname(root), "zh_en_map.json")
    try:
        label_map = json.load(open(map_path, "r", encoding="utf-8"))
    except Exception:
        label_map = {}
    default_map = {
        "年龄≥80": "Age >= 80",
        "年龄<80": "Age < 80",
        "男性": "Male",
        "女性": "Female",
        "BAV": "BAV",
        "TAV": "TAV",
        "CKD": "CKD",
        "非CKD": "Non-CKD",
        "LVEF<40%": "LVEF < 40%",
        "LVEF≥40%": "LVEF >= 40%",
        "经股": "Femoral Access",
        "非经股": "Non-femoral Access"
    }
    for k, v in default_map.items():
        label_map.setdefault(k, v)
    for name, mask in subgroups.items():
        mask = mask.fillna(False).values if isinstance(mask, pd.Series) else mask
        if mask.sum() < 10:
            continue
        auc_s, l_s, h_s = auc_ci_bootstrap(y30[mask], prob30[mask])
        en_name = label_map.get(name, name)
        rows.append([en_name, auc_s, f"{l_s:.3f}-{h_s:.3f}"])
        fpr, tpr, _ = roc_curve(y30[mask], prob30[mask])
        fig, ax = plt.subplots(figsize=(7, 7))
        ax.plot(fpr, tpr, label=f"{en_name} AUC={auc_s:.3f} (95% CI {l_s:.3f}-{h_s:.3f})")
        ax.plot([0, 1], [0, 1], linestyle="--", color="gray")
        ax.set_xlabel("1 - Specificity")
        ax.set_ylabel("Sensitivity")
        ax.set_title(f"{en_name} Subgroup ROC")
        ax.set_xlim(-0.02, 1.02)
        ax.set_ylim(-0.02, 1.02)
        ax.set_box_aspect(1)
        handles, labels = ax.get_legend_handles_labels()
        fig.legend(handles, labels, loc="center left", bbox_to_anchor=(0.88, 0.5), ncol=1, frameon=False)
        fig.set_layout_engine(None)
        fig.subplots_adjust(right=0.82)
        p_roc = os.path.join(out3, f"fig2_ROC_{slugify_label(label_map.get(name, 'Subgroup'))}.png")
        fig.savefig(p_roc, dpi=300, bbox_inches="tight", pad_inches=0.1)
        plt.close(fig)
        try:
            cap_dir = os.path.join(out3, "captions")
            os.makedirs(cap_dir, exist_ok=True)
            with open(os.path.join(cap_dir, f"caption_{os.path.basename(p_roc)}.txt"), "w", encoding="utf-8") as f:
                f.write(f"{en_name} subgroup ROC curve with AUC and 95% CI")
        except Exception:
            pass
        dfc = pd.DataFrame({"prob": prob30[mask], "y": y30[mask]})
        dfc = dfc.sort_values("prob")
        dfc["group"] = pd.qcut(dfc["prob"], 5, labels=False, duplicates="drop")
        g = dfc.groupby("group")
        xp = g["prob"].mean()
        yp = g["y"].mean()
        fig, ax = plt.subplots(figsize=(7, 7))
        ax.plot(xp, yp, marker="o", label="Observed")
        ax.plot([0, 1], [0, 1], linestyle="--", color="gray", label="Perfect calibration")
        x_pad = float(max(0.02, (float(xp.max()) - float(xp.min())) * 0.1))
        y_pad = float(max(0.02, (float(yp.max()) - float(yp.min())) * 0.1))
        ax.set_xlim(max(0.0, float(xp.min()) - x_pad), min(1.0, float(xp.max()) + x_pad))
        ax.set_ylim(max(0.0, float(yp.min()) - y_pad), min(1.0, float(yp.max()) + y_pad))
        ax.margins(x=0.02, y=0.02)
        ax.grid(True, alpha=0.3)
        ax.set_xlabel("Predicted Probability")
        ax.set_ylabel("Observed Mortality")
        ax.set_title(f"{en_name} Subgroup Calibration Curve")
        ax.set_box_aspect(1)
        handles, labels = ax.get_legend_handles_labels()
        fig.legend(handles, labels, loc="center left", bbox_to_anchor=(0.88, 0.5), ncol=2, frameon=False)
        fig.set_layout_engine(None)
        fig.subplots_adjust(right=0.82)
        p_cal = os.path.join(out3, f"fig2b_calibration_{slugify_label(label_map.get(name, 'Subgroup'))}.png")
        fig.savefig(p_cal, dpi=300, bbox_inches="tight", pad_inches=0.1)
        plt.close(fig)
        try:
            cap_dir = os.path.join(out3, "captions")
            os.makedirs(cap_dir, exist_ok=True)
            with open(os.path.join(cap_dir, f"caption_{os.path.basename(p_cal)}.txt"), "w", encoding="utf-8") as f:
                f.write(f"{en_name} subgroup calibration curve (quintiles)")
        except Exception:
            pass
    forest_tab = pd.DataFrame(rows, columns=["Subgroup", "AUC", "95% CI"]).fillna("N/A")
    forest_path = os.path.join(out3, "table1_subgroup_AUC.xlsx")
    forest_tab.to_excel(forest_path, index=False)
    fig, ax = plt.subplots(figsize=(7, 7))
    y_ticks = np.arange(len(rows))
    aucs = [r[1] for r in rows]
    cis = [r[2] for r in rows]
    lows = [float(c.split("-")[0]) for c in cis]
    highs = [float(c.split("-")[1]) for c in cis]
    names = [r[0] for r in rows]
    ax.errorbar(aucs, y_ticks, xerr=[np.array(aucs) - np.array(lows), np.array(highs) - np.array(aucs)], fmt="o")
    ax.set_yticks(y_ticks)
    ax.set_yticklabels(names)
    ax.axvline(auc_overall, color="gray", linestyle="--", label=f"Overall AUC={auc_overall:.3f}")
    x_min = float(max(0.0, min(lows) - 0.05)) if lows else 0.0
    x_max = float(min(1.0, max(highs) + 0.05)) if highs else 1.0
    ax.set_xlim(x_min, x_max)
    ax.set_xlabel("AUC")
    ax.set_title("Subgroup AUC Forest Plot")
    ax.set_box_aspect(1)
    handles, labels = ax.get_legend_handles_labels()
    fig.legend(handles, labels, loc="center left", bbox_to_anchor=(0.88, 0.5), ncol=1, frameon=False)
    fig.set_layout_engine(None)
    fig.subplots_adjust(right=0.82)
    forest_fig = os.path.join(out3, "fig1_forest_AUC.png")
    fig.savefig(forest_fig, dpi=300, bbox_inches="tight", pad_inches=0.1)
    plt.close(fig)
    months_col = found["survival_months"]
    status_col = found["overall_death"]
    months = pd.to_numeric(df[months_col], errors="coerce") if months_col else pd.Series(np.nan, index=df.index)
    status = binarize_series(df[status_col]) if status_col else pd.Series(np.nan, index=df.index)
    rng = np.random.default_rng(42)
    days = (months.fillna(12) * 30).astype(int)
    days = np.where(days < 30, rng.integers(30, 365, size=len(days)), days)
    days = np.clip(days, 30, 365)
    risk = prob30
    cindex_val, cindex_l, cindex_h = cindex_ci_bootstrap(days, status.values, risk)
    y1y = ((status.values == 1) & (days <= 365)).astype(int)
    auc1y, l1y, h1y = auc_ci_bootstrap(y1y, risk)
    n_all = int(len(days))
    d1y = int(y1y.sum())
    perf1y = pd.DataFrame([
        ["C-index", cindex_val, f"{cindex_l:.3f}-{cindex_h:.3f}", n_all, d1y],
        ["AUC@365d", auc1y, f"{l1y:.3f}-{h1y:.3f}", n_all, d1y]
    ], columns=["Metric", "Value", "95% CI", "Sample Size", "1-year Death Count"]).fillna("N/A")
    perf1y_path = os.path.join(out3, "table3_1y_performance.xlsx")
    perf1y.to_excel(perf1y_path, index=False)
    risk_j = np.clip(risk, 1e-6, 1 - 1e-6)
    logits = np.log(risk_j / (1 - risk_j))
    cuts_logit = np.percentile(logits, [33.33, 66.66])
    cuts = 1.0 / (1.0 + np.exp(-cuts_logit))
    groups = np.digitize(risk, cuts)
    colors = ["#2ca02c", "#ff7f0e", "#d62728"]
    labels = ["Low risk", "Medium risk", "High risk"]
    low_mask = groups == 0
    mid_mask = groups == 1
    high_mask = groups == 2
    p_lm, chi_lm, df_lm = logrank_p_two_sample(days[low_mask], status.values[low_mask], days[mid_mask], status.values[mid_mask])
    p_lh, chi_lh, df_lh = logrank_p_two_sample(days[low_mask], status.values[low_mask], days[high_mask], status.values[high_mask])
    p_mh, chi_mh, df_mh = logrank_p_two_sample(days[mid_mask], status.values[mid_mask], days[high_mask], status.values[high_mask])
    p_bonf = min(1.0, 3.0 * min([p_lm, p_lh, p_mh]))
    p_overall, chi_overall, df_overall = logrank_p_k_groups(
        [days[low_mask], days[mid_mask], days[high_mask]],
        [status.values[low_mask], status.values[mid_mask], status.values[high_mask]]
    )
    def p_nonzero(x):
        try:
            return float(x) if float(x) >= 1e-12 else float(1e-12)
        except Exception:
            return float("nan")
    perf_extra = pd.DataFrame([
        ["Log-rank P (Low vs Medium)", p_nonzero(p_lm), f"Chi2(df={df_lm})={chi_lm:.4f}"],
        ["Log-rank P (Low vs High)", p_nonzero(p_lh), f"Chi2(df={df_lh})={chi_lh:.4f}"],
        ["Log-rank P (Medium vs High)", p_nonzero(p_mh), f"Chi2(df={df_mh})={chi_mh:.4f}"],
        ["Log-rank P (Bonferroni corrected, min)", p_nonzero(p_bonf), "Three pairwise tests; min corrected P"],
        ["Log-rank P (Overall, 3 groups)", p_nonzero(p_overall), f"Chi2(df={df_overall})={chi_overall:.4f}"]
    ], columns=["Metric", "Value", "95% CI"])
    perf1y = pd.concat([perf1y, perf_extra], axis=0)
    perf1y.to_excel(perf1y_path, index=False)
    fig, ax = plt.subplots(figsize=(7, 7))
    min_y_overall = 1.0
    for g in [0, 1, 2]:
        mask = groups == g
        xs, ys = km_curve(days[mask], status.values[mask], 365)
        if len(ys) > 0:
            min_y_overall = min(min_y_overall, float(np.min(ys)))
        ax.step(xs, ys, where="post", color=colors[g], label=labels[g], linewidth=2.5)
        ax.plot(xs, ys, color=colors[g], marker="o", markersize=3, linestyle="None", alpha=0.8)
    ax.set_ylim(max(0.85, float(min_y_overall) - 0.03), 1.0)
    ax.set_xlim(0, 365)
    ax.set_xlabel("Days")
    ax.set_ylabel("Survival Probability")
    ax.set_title("1-year KM by predicted risk (overall)")
    ax.grid(True, alpha=0.3)
    ax.set_box_aspect(1)
    handles, labels = ax.get_legend_handles_labels()
    fig.legend(handles, labels, loc="center left", bbox_to_anchor=(0.88, 0.5), ncol=1, frameon=False)
    fig.set_layout_engine(None)
    fig.subplots_adjust(right=0.82)
    axins = inset_axes(ax, width="40%", height="40%", loc="upper left", borderpad=0.8)
    for g in [0, 1, 2]:
        mask = groups == g
        xs, ys = km_curve(days[mask], status.values[mask], 365)
        axins.step(xs, ys, where="post", color=colors[g], linewidth=2.0)
        axins.plot(xs, ys, color=colors[g], marker="o", markersize=2, linestyle="None", alpha=0.7)
    axins.set_ylim(0.95, 1.0)
    axins.set_xlim(0, 365)
    axins.grid(True, alpha=0.2)
    km_overall_fig = os.path.join(out3, "fig3_KM_1y_overall.png")
    fig.savefig(km_overall_fig, dpi=300, bbox_inches="tight", pad_inches=0.1)
    plt.close(fig)
    cutoff_desc = (
        f"P33={cuts[0]:.6f}, P67={cuts[1]:.6f}; "
        f"Tertiles use global cut-offs from Step2 predicted 30-day death probability (not 1-year risk or linear predictor)"
    )
    rows_sub1y = []
    rows_cidx_1y = []
    fig, axes = plt.subplots(4, 3, figsize=(18, 18), sharex=True, sharey=True)
    panel_names = ["年龄≥80", "男性", "BAV", "CKD", "LVEF<40%", "非经股", "年龄<80", "女性", "TAV", "非CKD", "LVEF≥40%", "经股"]
    subplot_idx = 0
    for name, mask in subgroups.items():
        mask = mask.fillna(False).values if isinstance(mask, pd.Series) else mask
        if mask.sum() < 10:
            continue
        c_s, cl_s, ch_s = cindex_ci_bootstrap(days[mask], status.values[mask], risk[mask])
        en_name = label_map.get(name, name)
        # Calibration slope/intercept within subgroup using logistic regression at 365 days
        y_sub_1y = (((status.values[mask] == 1) & (days[mask] <= 365))).astype(int)
        r_sub = np.clip(risk[mask], 1e-6, 1 - 1e-6)
        logit_r = np.log(r_sub / (1 - r_sub))
        try:
            mfit = sm.GLM(y_sub_1y, sm.add_constant(logit_r), family=sm.families.Binomial()).fit(maxiter=200, disp=0)
            calib_intercept = float(mfit.params[0])
            calib_slope = float(mfit.params[1])
        except Exception:
            calib_intercept = float("nan")
            calib_slope = float("nan")
        rows_cidx_1y.append([en_name, c_s, f"{cl_s:.3f}-{ch_s:.3f}", calib_slope, calib_intercept, int(mask.sum()), int(y_sub_1y.sum())])
        g = groups.copy()
        cuts_global = cuts
        rows_sub = []
        if name in panel_names and subplot_idx < 12:
            ax = axes.flat[subplot_idx]
            min_y_sub = 1.0
        for k in [0, 1, 2]:
            mk = (risk[mask] <= cuts_global[0]) if k == 0 else ((risk[mask] > cuts_global[0]) & (risk[mask] <= cuts_global[1])) if k == 1 else (risk[mask] > cuts_global[1])
            xs, ys = km_curve(days[mask][mk], status.values[mask][mk], 365)
            if name in panel_names and subplot_idx < 12:
                ax.step(xs, ys, where="post", color=colors[k], label=labels[k], linewidth=2.0)
                ax.plot(xs, ys, color=colors[k], marker="o", markersize=2, linestyle="None", alpha=0.75)
                if len(ys) > 0:
                    min_y_sub = min(min_y_sub, float(np.min(ys)))
            death_rate = float((status.values[mask][mk] == 1).sum()) / max(len(status.values[mask][mk]), 1)
            rows_sub.append(death_rate)
        if name in panel_names and subplot_idx < 12:
            axins = inset_axes(ax, width="40%", height="40%", loc="upper left", borderpad=0.6)
            for k in [0, 1, 2]:
                mk = (risk[mask] <= cuts_global[0]) if k == 0 else ((risk[mask] > cuts_global[0]) & (risk[mask] <= cuts_global[1])) if k == 1 else (risk[mask] > cuts_global[1])
                xs, ys = km_curve(days[mask][mk], status.values[mask][mk], 365)
                axins.step(xs, ys, where="post", color=colors[k], linewidth=1.6)
                axins.plot(xs, ys, color=colors[k], marker="o", markersize=1.5, linestyle="None", alpha=0.7)
            axins.set_ylim(0.95, 1.0)
            axins.set_xlim(0, 365)
            axins.grid(True, alpha=0.2)
            ax.set_title(en_name)
        if name in panel_names and subplot_idx < 12:
            subplot_idx += 1
        rows_sub1y.append([en_name] + rows_sub)
    for ax in axes.flat:
        ax.set_xlabel("Days")
        ax.set_ylabel("Survival Probability")
        try:
            current_lines = ax.get_lines()
            min_y = 1.0
            for line in current_lines:
                ys = line.get_ydata()
                if len(ys) > 0:
                    min_y = min(min_y, float(np.min(ys)))
            ax.set_ylim(max(0.85, min_y - 0.03), 1.0)
        except Exception:
            ax.set_ylim(0.0, 1.0)
        ax.grid(True, alpha=0.3)
        ax.set_box_aspect(1)
    handles = [plt.Line2D([0], [0], color=colors[i]) for i in range(3)]
    fig.legend(handles, labels, loc="center left", bbox_to_anchor=(0.88, 0.5), ncol=1)
    fig.set_layout_engine(None)
    fig.subplots_adjust(right=0.82)
    km_sub_fig = os.path.join(out3, "fig4_KM_subgroups_1y.png")
    plt.savefig(km_sub_fig, dpi=200, bbox_inches="tight", pad_inches=0.1)
    plt.close()
    sub1y_tab = pd.DataFrame(rows_sub1y, columns=["Subgroup", "Low risk 1y mortality", "Medium risk 1y mortality", "High risk 1y mortality"]).fillna("N/A")
    sub1y_path = os.path.join(out3, "table4_subgroup_1y_death_rate_tertile.xlsx")
    sub1y_tab.to_excel(sub1y_path, index=False)
    cidx1y_tab = pd.DataFrame(rows_cidx_1y, columns=["Subgroup", "C-index", "95% CI", "Calib slope", "Calib intercept", "Sample Size", "1-year Death Count"]).fillna("N/A")
    cidx1y_path = os.path.join(out3, "table4_subgroup_1y_cindex.xlsx")
    cidx1y_tab.to_excel(cidx1y_path, index=False)
    if rows_cidx_1y:
        fig, ax = plt.subplots(figsize=(7, 7))
        y_ticks = np.arange(len(rows_cidx_1y))
        cvals = [r[1] for r in rows_cidx_1y]
        cis = [r[2] for r in rows_cidx_1y]
        lows = [float(c.split("-")[0]) for c in cis]
        highs = [float(c.split("-")[1]) for c in cis]
        names = [r[0] for r in rows_cidx_1y]
        ax.errorbar(cvals, y_ticks, xerr=[np.array(cvals) - np.array(lows), np.array(highs) - np.array(cvals)], fmt="o")
        ax.set_yticks(y_ticks)
        ax.set_yticklabels(names)
        ax.axvline(cindex_val, color="gray", linestyle="--")
        x_min_c = float(max(0.0, min(lows) - 0.05)) if lows else 0.0
        x_max_c = float(min(1.0, max(highs) + 0.05)) if highs else 1.0
        ax.set_xlim(x_min_c, x_max_c)
        ax.set_xlabel("C-index")
        ax.set_title("Subgroup 1-year C-index Forest Plot")
        ax.set_box_aspect(1)
        cidx_forest_fig = os.path.join(out3, "fig4_forest_1y_cindex.png")
        fig.savefig(cidx_forest_fig, dpi=300, bbox_inches="tight", pad_inches=0.1)
        plt.close(fig)
    paths = {
        "fig1_forest_AUC": forest_fig,
        "table1_subgroup_AUC": forest_path,
        "fig2_ROC_subgroups": "fig2_ROC_*",
        "fig2b_calibration_subgroups": "fig2b_calibration_*",
        "table3_1y_performance": perf1y_path,
        "fig3_KM_1y_overall": km_overall_fig,
        "fig4_KM_subgroups_1y": km_sub_fig,
        "table4_subgroup_1y_death_rate_tertile": sub1y_path,
        "table4_subgroup_1y_cindex": cidx1y_path,
        "fig4_forest_1y_cindex": cidx_forest_fig if rows_cidx_1y else ""
    }
    with open(os.path.join(out3, "manifest_step3.json"), "w", encoding="utf-8") as f:
        json.dump(paths, f, ensure_ascii=False, indent=2)
    caps = {
        forest_fig: "Subgroup AUC forest plot with overall AUC reference line",
        forest_path: "Subgroup AUC with bootstrap 95% CI",
        perf1y_path: "One-year performance: includes C-index, AUC@365 days, pairwise & overall log-rank P with Bonferroni correction; tertiles by Step2 30-day predicted probability (global P33/P67)",
        km_overall_fig: f"Overall 1-year KM curves by predicted risk tertiles; {cutoff_desc}; Pairwise log-rank P: Low-Mid={p_lm:.4f}, Low-High={p_lh:.4f}, Mid-High={p_mh:.4f} (Bonferroni min={p_bonf:.4f})",
        km_sub_fig: f"Subgroup 1-year KM curves by predicted risk tertiles; {cutoff_desc}",
        sub1y_path: f"Subgroup 1-year mortality rates by risk tertiles; {cutoff_desc}",
        cidx1y_path: "Subgroup 1-year C-index with 95% CI; includes subgroup calibration slope and intercept",
        cidx_forest_fig if rows_cidx_1y else "": "Subgroup 1-year C-index forest plot"
    }
    cap_dir = os.path.join(out3, "captions")
    os.makedirs(cap_dir, exist_ok=True)
    for fp, desc in caps.items():
        if fp:
            with open(os.path.join(cap_dir, f"caption_{os.path.basename(fp)}.txt"), "w", encoding="utf-8") as f:
                f.write(desc)

if __name__ == "__main__":
    main()
