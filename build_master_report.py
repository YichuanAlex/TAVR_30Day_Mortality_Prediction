import os
import json
import glob
import pandas as pd
import subprocess

def read_text(path):
    try:
        return open(path, "r", encoding="utf-8").read()
    except Exception:
        return ""

def list_md_files(root):
    parts = [
        ("Part 1", os.path.join(root, "part1.md"), sorted(glob.glob(os.path.join(root, "output_1", "part1_step*_*.md")))),
        ("Part 2", os.path.join(root, "part2.md"), sorted(glob.glob(os.path.join(root, "output_2", "part2_step*_*.md")))),
        ("Part 3", os.path.join(root, "part3.md"), sorted(glob.glob(os.path.join(root, "output_3", "part3_step*_*.md")))),
    ]
    return parts

def load_manifests(root):
    man1 = os.path.join(root, "output_1", "manifest_step1.json")
    man2 = os.path.join(root, "output_2", "manifest_step2.json")
    man3 = os.path.join(root, "output_3", "manifest_step3.json")
    out = []
    for p in [man1, man2, man3]:
        if os.path.exists(p):
            try:
                out.append(json.load(open(p, "r", encoding="utf-8")))
            except Exception:
                out.append({})
        else:
            out.append({})
    return out

def caption_for(path):
    d = os.path.dirname(path)
    b = os.path.basename(path)
    cap_path = os.path.join(d, "captions", f"caption_{b}.txt")
    if os.path.exists(cap_path):
        c = read_text(cap_path).strip()
        if c:
            return c
    name = os.path.splitext(b)[0].replace("_", " ").strip()
    return name

def rel_path(root, path):
    if os.path.isabs(path):
        try:
            return os.path.relpath(path, root)
        except Exception:
            return path
    return path

def df_to_md(df, max_cols=30, max_rows=1000):
    df2 = df.copy()
    if df2.shape[1] > max_cols:
        df2 = df2.iloc[:, :max_cols]
    if max_rows is not None and df2.shape[0] > max_rows:
        df2 = df2.iloc[:max_rows, :]
    cols = [str(c) for c in df2.columns]
    lines = []
    lines.append("| " + " | ".join(cols) + " |")
    lines.append("| " + " | ".join(["---"] * len(cols)) + " |")
    for _, row in df2.iterrows():
        vals = []
        for c in df2.columns:
            v = row[c]
            if isinstance(v, float):
                vals.append(f"{v:.6g}")
            else:
                vals.append(str(v))
        lines.append("| " + " | ".join(vals) + " |")
    return "\n".join(lines)

def insert_figures_tables(root, manifest, title):
    out = []
    out.append(f"\n\n## {title} 附：图与表\n")
    items = []
    for k, v in manifest.items():
        if not v:
            continue
        paths = []
        if isinstance(v, str):
            if "*" in v:
                base = v
                if not os.path.isabs(base):
                    base = os.path.join(root, base)
                paths.extend(glob.glob(base))
            else:
                paths.append(v)
        for p in paths:
            if not os.path.isabs(p):
                p = os.path.join(root, p)
            if not os.path.exists(p):
                continue
            items.append(p)
    for p in items:
        ext = os.path.splitext(p)[1].lower()
        cap = caption_for(p)
        rp = rel_path(root, p)
        if ext in [".png", ".jpg", ".jpeg"]:
            out.append(f"\n**图**\n")
            out.append(f"![{cap}]({rp})\n")
            out.append(f"{cap}\n")
        elif ext in [".xlsx", ".csv"]:
            try:
                df = pd.read_excel(p, engine="openpyxl") if ext == ".xlsx" else pd.read_csv(p)
            except Exception:
                df = None
            out.append(f"\n**表**\n")
            out.append(f"标题：{cap}\n")
            if df is not None:
                out.append(df_to_md(df))
            else:
                out.append(f"[源文件]({rp})\n")
        elif ext == ".json":
            try:
                js = json.load(open(p, "r", encoding="utf-8"))
                txt = json.dumps(js, ensure_ascii=False, indent=2)
            except Exception:
                txt = read_text(p)
            out.append(f"\n**数据**\n")
            out.append(f"标题：{cap}\n")
            out.append("\n```\n")
            out.append(txt)
            out.append("\n```\n")
    return "\n".join(out)

def build_master(root):
    parts = list_md_files(root)
    mans = load_manifests(root)
    sections = []
    for i, (title, outline, steps) in enumerate(parts, start=1):
        sections.append(f"# {title}\n")
        sections.append(read_text(outline))
        for s in steps:
            sections.append("\n---\n")
            sections.append(read_text(s))
        sections.append(insert_figures_tables(root, mans[i - 1], title))
    master = "\n\n".join(sections)
    outp = os.path.join(root, "TAVR_master_report.md")
    with open(outp, "w", encoding="utf-8") as f:
        f.write(master)
    return outp

def to_docx(root, md_path):
    docx_path = os.path.join(root, "TAVR_master_report.docx")
    try:
        subprocess.run(["pandoc", md_path, "-o", docx_path, "--resource-path", root], check=True)
        return docx_path
    except Exception:
        return ""

def main():
    root = os.path.dirname(os.path.abspath(__file__))
    p = build_master(root)
    d = to_docx(root, p)
    print(p)
    if d:
        print(d)

if __name__ == "__main__":
    main()
