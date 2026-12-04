"""CP 2.5 · Bảng tổng hợp cho dashboard phần B (Người 1). Chỉ số đếm, không có chữ người học."""
from common import *
import numpy as np
D = OUT / "dashboard" / "data"; D.mkdir(parents=True, exist_ok=True)
e = in_window(E); e = e[e.ma_hv.isin(KEEP)]

# --- B1 · Video: người học bỏ dở ở đâu (đường giữ chân) ---
p = pair_coverage(e, drop_implausible=True).dropna(subset=["do_dai_giay"])
p = p[p.giay_gop > 0]   # chỉ cặp có phát ít nhất 1 giây
marks = np.arange(0, 101, 5)
def reach(doan, L):
    # đã xem tới mốc x% nếu đoạn gộp phủ vị trí x% (mốc 0% = có phát từ đầu)
    return [any(a <= m / 100 * L + 1e-6 <= b + 1 for a, b in doan) for m in marks]
R = np.array([reach(d, L) for d, L in zip(p.doan, p.do_dai_giay)])
ret = pd.DataFrame({"moc_pct": marks, "so_cap_con_xem": R.sum(0), "ty_le": (R.sum(0) / len(p)).round(3)})
ret["mau_so"] = len(p)
ret.to_csv(D / "B1_video_giu_chan.csv", index=False)
print("B1 mẫu số (cặp có phát):", len(p)); print(ret.iloc[::2].to_string(index=False))
# theo ngày học: % cặp xem hết
byday = p.groupby("ngay_hoc").agg(cap=("ma_hv", "size"), xem_het=("pct_gop", lambda s: (s >= .9).mean().round(3)), nguoi=("ma_hv", "nunique")).reset_index()
byday.to_csv(D / "B1b_video_xem_het_theo_ngay_hoc.csv", index=False)
print(byday.to_string(index=False))

# --- B2 · Trợ giảng AI: hỏi lúc nào, ở đoạn nào ---
c = in_window(C); c = c[c.ma_hv.isin(KEEP)].copy()
c["nut"] = is_button(c.cau_hoc_vien_viet)
c["loai"] = np.where(c.nut, "bam_nut", np.where(c.kieu.eq("reply"), "tra_loi_ban_AI", "tu_viet"))
c["bin_30s"] = (c.vi_tri_trong_video_giay // 30 * 30)
b2 = c.dropna(subset=["vi_tri_trong_video_giay"]).groupby(["ngay_hoc", "bin_30s", "loai"]).size().rename("so_tin").reset_index()
b2.to_csv(D / "B2_ai_vi_tri_theo_ngay_hoc.csv", index=False)
print("B2 tin trong cửa sổ:", len(c), "| có vị trí:", int(c.vi_tri_trong_video_giay.notna().sum()), "| loại:", c.loai.value_counts().to_dict())
c["gio"] = c.thoi_diem_vn.dt.hour
c.groupby(["gio", "loai"]).size().rename("so_tin").reset_index().to_csv(D / "B2b_ai_theo_gio.csv", index=False)
top = c[c.loai == "tu_viet"].groupby(["ngay_hoc", "bin_30s"]).size().sort_values(ascending=False).head(8)
print("điểm nóng tin tự viết (ngày học, giây):"); print(top.to_string())

# --- nhịp sau khi lọc (CP 1.4 tính lại) ---
ev = pd.concat([d[["ma_hv", "thoi_diem_vn"]] for d in (S, E, C, NV)]); ev = ev[ev.ma_hv.isin(KEEP)]
w = ev.assign(w=ev.thoi_diem_vn.dt.to_period("W")).groupby("w").ma_hv.nunique()
w.rename("nguoi_hoat_dong").to_csv(D / "nhip_theo_tuan.csv")
print("người/tuần (đã lọc):", w.to_dict())
vo = e[e.su_kien == "video_opened"].assign(d=lambda x: x.thoi_diem_vn.dt.date)
pk = vo.groupby("ngay_hoc").d.agg(lambda s: f"{s.value_counts().idxmax():%d/%m} ({s.value_counts().iloc[0]/len(s):.0%})")
print("ngày lịch đỉnh của từng ngày học:", pk.to_dict())
ss = S[(S.su_kien == "session_started") & S.ma_hv.isin(KEEP)]
print("phiên theo thứ:", ss.thoi_diem_vn.dt.day_name().value_counts().to_dict())
print("giờ đỉnh:", ss.thoi_diem_vn.dt.hour.value_counts().head(3).to_dict())
