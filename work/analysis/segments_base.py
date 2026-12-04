"""CP 4.1 · Số đếm hành vi mỗi người (đã lọc, cửa sổ 07/10–30/11)."""
from common import *
import numpy as np
e = in_window(E); e = e[e.ma_hv.isin(KEEP)]
c = in_window(C); c = c[c.ma_hv.isin(KEEP)].copy(); c["nut"] = is_button(c.cau_hoc_vien_viet)
s = in_window(S); s = s[s.ma_hv.isin(KEEP)]
nv = in_window(NV); nv = nv[nv.ma_hv.isin(KEEP)]
ne = NE[NE.ma_hv.isin(KEEP)]
ev = pd.concat([d[["ma_hv", "thoi_diem_vn"]] for d in (s, e, c, nv)])
P = ev.groupby("ma_hv").agg(so_ngay=("thoi_diem_vn", lambda x: x.dt.date.nunique()))
p = pair_coverage(e, drop_implausible=True).dropna(subset=["do_dai_giay"])
P["video_mo"] = p.groupby("ma_hv").size()
P["video_xem_het"] = p[p.pct_gop >= 0.9].groupby("ma_hv").size()
P["tin_tu_viet"] = c[~c.nut & (c.kieu != "reply")].groupby("ma_hv").size()
P["tra_loi_ban_AI"] = c[c.kieu == "reply"].groupby("ma_hv").size()
P["tin_bam_nut"] = c[c.nut].groupby("ma_hv").size()
P["so_mo"] = nv[nv.su_kien == "so_hieu_bai_opened"].groupby("ma_hv").size()
P["so_y_viet"] = ne.groupby("ma_hv").size()
P["so_nho_nhan_xet"] = ne.groupby("ma_hv").so_lan_nho_nhan_xet.sum()
P = P.fillna(0).astype(int).join(FLAGS.set_index("ma_hv")[["nhom_lop"]])
P.to_csv(OUT / "clean" / "per_person.csv")
if __name__ == "__main__":
    print("người hoạt động:", len(P))
    print(P.describe(percentiles=[.25, .5, .75, .9, .95]).round(1).T.to_string())
    for col in ["so_ngay", "tin_tu_viet", "tra_loi_ban_AI"]:
        print(col, P[col].value_counts().sort_index().head(12).to_dict())
    print("có viết sổ:", (P.so_y_viet > 0).sum(), "| có trả lời bạn AI:", (P.tra_loi_ban_AI > 0).sum(), "| tự viết ≥5:", (P.tin_tu_viet >= 5).sum())
