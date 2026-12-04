"""CP 4.1 · Chia nhóm theo số đếm hành vi + bảng so ba tính năng (dùng chỉ số KHÁC chỉ số chia nhóm)."""
from segments_base import *
NGAY_DEU = 3          # >= 3 ngày có hoạt động: quay lại qua nhiều buổi học (nhịp theo ngày học, Chặng 1)
TU_VIET = 5           # >= 5 tin tự viết (bỏ tin bấm nút): top ~12% người hoạt động
TRA_LOI = 2           # >= 2 lần trả lời bạn học AI
def seg(r):
    if r.so_ngay < NGAY_DEU: return "1_ghe_qua"
    if r.tin_tu_viet >= TU_VIET or r.tra_loi_ban_AI >= TRA_LOI or r.so_y_viet >= 1: return "3_chu_dong"
    return "2_hoc_deu"
P["nhom"] = P.apply(seg, axis=1)
# bảng so: chỉ số KHÔNG dùng để chia nhóm
g = P.groupby("nhom")
T = pd.DataFrame({
    "so_nguoi": g.size(), "pct_nguoi_hd": (g.size() / len(P) * 100).round(1),
    "video_mo_tb": g.video_mo.mean().round(1),
    "video_xem_het_tb": g.video_xem_het.mean().round(1),
    "pct_cap_xem_het": (g.video_xem_het.sum() / g.video_mo.sum() * 100).round(1),
    "pct_co_bam_nut": (g.tin_bam_nut.apply(lambda s: (s > 0).mean()) * 100).round(1),
    "tin_bam_nut_tb": g.tin_bam_nut.mean().round(1),
    "pct_mo_so": (g.so_mo.apply(lambda s: (s > 0).mean()) * 100).round(1),
})
# hidden share (video chạy ở tab khác) theo nhóm
fl = e[e.su_kien == "video_segments_flushed"].merge(P[["nhom"]], left_on="ma_hv", right_index=True)
T["pct_lan_gui_hidden"] = (fl.groupby("nhom").ly_do_ghi.apply(lambda s: (s == "hidden").mean()) * 100).round(1)
print(T.to_string())
print("\nnhóm lớp trong từng nhóm:"); print(pd.crosstab(P.nhom_lop, P.nhom).to_string())
T.reset_index().to_csv(OUT / "dashboard" / "data" / "C_phan_nhom.csv", index=False)
P.to_csv(OUT / "clean" / "per_person.csv")
pro = P[P.nhom == "3_chu_dong"].copy()
pro["diem"] = pro.tin_tu_viet + 2 * pro.tra_loi_ban_AI + 2 * pro.so_y_viet
print("\nTop pro:"); print(pro.sort_values("diem", ascending=False).head(15).to_string())
