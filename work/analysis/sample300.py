"""CP 3.4 · Mẫu 300 tin (đã lọc, seed 300) + ngữ cảnh cho model gắn nhãn.
- work/3-labeling/sample300_ids.csv     : chỉ mã tin (nộp được)
- work/3-labeling/_private/sample300.csv : có chữ + ngữ cảnh (KHÔNG commit, đã .gitignore)
Ngữ cảnh giống phiếu tay: tin reply kèm lời AI đang được trả lời; mọi tin kèm tin trước của cùng người, cùng bài, cách ≤ 45 phút."""
from common import *
SEED = 300
c = C[C.ma_hv.isin(KEEP)].sort_values(["ma_hv", "thoi_diem_vn"]).copy()
prev = c.groupby(["ma_hv", "video"]).shift()
gap = (c.thoi_diem_vn - prev.thoi_diem_vn).dt.total_seconds()
c["tin_truoc"] = prev.cau_hoc_vien_viet.where(gap <= 45 * 60)
s = c.sample(300, random_state=SEED)
s[["ma_tin"]].to_csv(OUT / "3-labeling" / "sample300_ids.csv", index=False)
s[["ma_tin", "kieu", "agent_duoc_goi", "dang_lam_bai", "loi_ai_dang_duoc_tra_loi", "tin_truoc", "cau_hoc_vien_viet"]] \
    .to_csv(OUT / "3-labeling" / "_private" / "sample300.csv", index=False, encoding="utf-8-sig")
print("mẫu:", len(s), "| reply:", int((s.kieu == "reply").sum()), "| có tin trước:", int(s.tin_truoc.notna().sum()),
      "| bấm nút:", int(is_button(s.cau_hoc_vien_viet).sum()), "| trùng phiếu tay:",
      len(set(s.ma_tin) & set(pd.read_csv(OUT.parent / "data" / "hand_label_sheet.csv", encoding="utf-8-sig").ma_tin)))
