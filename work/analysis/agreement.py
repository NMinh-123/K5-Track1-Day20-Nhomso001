"""CP 3.5 · Độ khớp nhãn A (Người 1 phân tích).

Đầu vào:
- data/hand_label_sheet.csv : cột nhan_nguoi_1, nhan_nguoi_2, nhan_chot (cặp điền tay, KHÔNG dùng AI)
- work/3-labeling/model_handsheet_v1.csv, model_handsheet_v2.csv : model gắn 30 tin phiếu tay (cột ma_tin, nhan_A), N2 xuất

Chạy: python3 agreement.py   -> in số khớp, bảng nhầm lẫn (markdown), danh sách tin model sai.
Quy ước chia nửa: stt 1–15 = nửa SỬA prompt, stt 16–30 = nửa CHẤM lại (không sửa và chấm trên cùng nhóm tin).
"""
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
LABELS = ["coc_loc", "ngoai_bai", "bam_nut", "dap_ngan", "tu_hoi", "hoi_sau", "neu_y_rieng"]

h = pd.read_csv(ROOT / "data" / "hand_label_sheet.csv", encoding="utf-8-sig")
for col in ["nhan_nguoi_1", "nhan_nguoi_2", "nhan_chot"]:
    h[col] = h[col].astype("string").str.strip()


def kappa(a, b):
    a, b = pd.Series(a).reset_index(drop=True), pd.Series(b).reset_index(drop=True)
    po = (a == b).mean()
    pe = sum((a == l).mean() * (b == l).mean() for l in set(a) | set(b))
    return (po - pe) / (1 - pe) if pe < 1 else float("nan")


def report(name, a, b):
    m = a.notna() & b.notna()
    k = (a[m] == b[m]).sum()
    print(f"| {name} | {k} / {m.sum()} | {k / max(m.sum(), 1):.0%} | κ = {kappa(a[m], b[m]):.2f} |")


def confusion(truth, pred):
    t = pd.Categorical(truth, categories=LABELS)
    p = pd.Categorical(pred, categories=LABELS)
    cm = pd.crosstab(t, p, dropna=False)
    lines = ["| | " + " | ".join(LABELS) + " |", "|---|" + "---|" * len(LABELS)]
    for l in LABELS:
        lines.append(f"| {l} | " + " | ".join(str(cm.loc[l, c]) if cm.loc[l, c] else "" for c in LABELS) + " |")
    return "\n".join(lines)


bad = set(pd.concat([h.nhan_nguoi_1, h.nhan_nguoi_2, h.nhan_chot]).dropna()) - set(LABELS)
if bad:
    print("⚠ nhãn lạ trên phiếu:", bad)

print("| So sánh | Khớp | % | Kappa |\n|---|---|---|---|")
report("Người 1 với người 2 (trước khi chốt)", h.nhan_nguoi_1, h.nhan_nguoi_2)

for v in ("v1", "v2"):
    f = ROOT / "work" / "3-labeling" / f"model_handsheet_{v}.csv"
    if not f.exists():
        print(f"(chưa có {f.name})")
        continue
    m = pd.read_csv(f).rename(columns={"nhan_A": f"model_{v}"})
    h = h.merge(m[["ma_tin", f"model_{v}"]], on="ma_tin", how="left")
    report(f"Model ({v}) với nhãn chốt · cả 30", h.nhan_chot, h[f"model_{v}"])
    for lab, part in (("nửa sửa 1–15", h.stt <= 15), ("nửa chấm 16–30", h.stt > 15)):
        report(f"Model ({v}) · {lab}", h.nhan_chot[part], h[f"model_{v}"][part])

if "model_v1" in h:
    print("\n## Bảng nhầm lẫn (prompt v1): hàng là nhãn chốt, cột là nhãn model\n")
    print(confusion(h.nhan_chot, h.model_v1))
    print("\n## Khớp theo từng nhãn (v1)")
    for l in LABELS:
        sub = h[h.nhan_chot == l]
        if len(sub):
            print(f"- {l}: {(sub.model_v1 == l).sum()}/{len(sub)}")
    print("\n## Tin model v1 gắn sai")
    print(h.loc[h.nhan_chot != h.model_v1, ["stt", "ma_tin", "nhan_chot", "model_v1"]].to_string(index=False))

# Người với người: lệch ở cặp nhãn nào
d = h[h.nhan_nguoi_1.notna() & h.nhan_nguoi_2.notna() & (h.nhan_nguoi_1 != h.nhan_nguoi_2)]
if len(d):
    print("\n## Hai người lệch ở cặp nhãn")
    print(d.groupby(["nhan_nguoi_1", "nhan_nguoi_2"]).size().sort_values(ascending=False).to_string())
