"""Ghi file nhãn tải từ trang chọn nhãn vào phiếu data/hand_label_sheet.csv (file duy nhất trong data/ được điền),
rồi chép mã tin + các cột nhãn sang work/3-labeling/hand-labels.csv (không có chữ tin).
Dùng: python3 merge_hand_labels.py 1 ~/Downloads/nhan_nguoi_1.csv"""
import sys
from pathlib import Path
import pandas as pd
ROOT = Path(__file__).resolve().parents[2]
who, src = sys.argv[1], Path(sys.argv[2]).expanduser()
col = f"nhan_nguoi_{who}"
sheet_p = ROOT / "data" / "hand_label_sheet.csv"
sheet = pd.read_csv(sheet_p, encoding="utf-8-sig", dtype=str)
new = pd.read_csv(src, encoding="utf-8-sig", dtype=str).fillna("")
miss = new[new.nhan == ""].ma_tin.tolist()
if miss:
    print("⚠ còn", len(miss), "tin chưa gắn:", miss)
m = dict(zip(new.ma_tin, new.nhan))
sheet[col] = sheet.ma_tin.map(m).where(lambda s: s.fillna("") != "", sheet[col])
notes = {r.ma_tin: f"N{who}: {r.ghi_chu}" for r in new.itertuples() if r.ghi_chu.strip()}
sheet["ghi_chu"] = [";".join(x for x in [str(g) if pd.notna(g) else "", notes.get(t, "")] if x) or pd.NA
                    for g, t in zip(sheet.ghi_chu, sheet.ma_tin)]
sheet.to_csv(sheet_p, index=False, encoding="utf-8-sig")
sheet[["stt", "ma_tin", "nhan_nguoi_1", "nhan_nguoi_2", "nhan_chot", "ghi_chu"]].to_csv(
    ROOT / "work" / "3-labeling" / "hand-labels.csv", index=False)
print(f"đã ghi {sheet[col].notna().sum()}/30 nhãn vào cột {col}")
