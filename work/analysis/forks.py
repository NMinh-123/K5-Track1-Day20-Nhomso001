"""CP 2.2 + ngã rẽ N1, N2, N3 (Người 1). In số theo hai phương án; xuất learners_clean.csv."""
from common import *
import numpy as np

F = FLAGS
print("== CP 2.2 · cờ lọc")
print("thử hệ thống (hành vi):", sorted(tester_by_behavior()))
summ = F.assign(loai=np.select([F.noi_bo, F.khong_ghi, F.thu_he_thong], ["noi_bo", "khong_ghi", "thu_he_thong"], "giu"))
print(summ.groupby("loai").agg(tk=("ma_hv", "size"), co_dau_vet=("co_dau_vet", "sum"), tin=("n05", "sum"), video_ev=("n04", "sum"), so_ev=("n08", "sum")))
out = F[["ma_hv", "nhom_lop", "noi_bo", "khong_ghi", "thu_he_thong", "co_dau_vet"]].assign(giu=F.ma_hv.isin(KEEP))
(OUT / "clean").mkdir(exist_ok=True)
out.to_csv(OUT / "clean" / "learners_clean.csv", index=False)
print("giữ:", out.giu.sum(), "/", len(out), "| giữ & có dấu vết:", int((out.giu & out.co_dau_vet).sum()))
print("tk không có dấu vết nào:", int((~F.co_dau_vet).sum()), "| theo nhóm:", F[~F.co_dau_vet].nhom_lop.value_counts().to_dict())

C["nut"] = is_button(C.cau_hoc_vien_viet)

def headline(keep, label, win=True):
    e = in_window(E) if win else E
    c = in_window(C) if win else C
    s = in_window(S) if win else S
    nv = in_window(NV) if win else NV
    e, c, s, nv = [d[d.ma_hv.isin(keep)] for d in (e, c, s, nv)]
    act = set(e.ma_hv) | set(c.ma_hv) | set(s.ma_hv) | set(nv.ma_hv)
    p = pair_coverage(e).dropna(subset=["do_dai_giay"])
    xh = (p.pct_gop >= 0.9).mean()
    tu = c[~c.nut]
    print(f"  {label}: hoạt động={len(act)} | cặp người×video={len(p)} xem hết(≥90%)={xh:.1%} | "
          f"tin={len(c)} (tự viết {len(tu)}) | người tự viết ≥1 tin={tu.ma_hv.nunique()} = {tu.ma_hv.nunique()/max(len(act),1):.1%} người hoạt động | "
          f"tin tự viết/người nhắn={len(tu)/max(tu.ma_hv.nunique(),1):.1f} | người mở sổ={nv[nv.su_kien=='so_hieu_bai_opened'].ma_hv.nunique()}")
    return act

print("\n== N1 · Lọc tài khoản (cửa sổ 07/10–30/11)")
headline(ALL, "Không lọc         ")
headline(KEEP_ALT, "Chỉ bỏ dev+coach  ")
ACT = headline(KEEP, "CHỌN: bỏ cả UAT   ")

print("\n== N2 · Ai hoạt động, khoảng nào")
for win, lab in [(False, "Toàn bộ 10/09–30/11"), (True, "CHỌN 07/10–30/11  ")]:
    e = (in_window(E) if win else E); c = (in_window(C) if win else C); s = (in_window(S) if win else S); nv = (in_window(NV) if win else NV)
    e, c, s, nv = [d[d.ma_hv.isin(KEEP)] for d in (e, c, s, nv)]
    a_any = set(e.ma_hv) | set(c.ma_hv) | set(s.ma_hv) | set(nv.ma_hv)
    a_sess = set(s[s.su_kien == "session_started"].ma_hv)
    a_learn = set(e[e.su_kien == "video_segments_flushed"].dropna(subset=["cac_doan_da_xem"]).ma_hv) | set(c.ma_hv) | set(NE[NE.ma_hv.isin(KEEP)].ma_hv)
    only_chat = set(c.ma_hv) - set(s.ma_hv) - set(e.ma_hv)
    tu = c[~c.nut]
    print(f"  {lab}: có dấu vết bất kỳ={len(a_any)} | có session_started={len(a_sess)} | có hành vi học (phát video/nhắn/viết sổ)={len(a_learn)} | chỉ có chat={len(only_chat)}")
    print(f"      % người tự viết ≥1 tin AI: /dấu vết bất kỳ = {tu.ma_hv.nunique()}/{len(a_any)} = {tu.ma_hv.nunique()/len(a_any):.1%}"
          f" | /hành vi học = {tu.ma_hv.nunique()/len(a_learn):.1%} | tính cả tin bấm nút /hành vi học = {c.ma_hv.nunique()}/{len(a_learn)} = {c.ma_hv.nunique()/len(a_learn):.1%}")
    if win:
        global ACT_LEARN; ACT_LEARN = a_learn
# K4 cohort bias
k4 = set(F[F.nhom_lop.isin(['3A', '3B'])].ma_hv) & KEEP
print("  K4 (3A,3B): chat trước 07/10 =", int(C[C.ma_hv.isin(k4) & (C.thoi_diem_vn < WIN_START)].shape[0]), "/", int(C[C.ma_hv.isin(k4)].shape[0]), "tin")

print("\n== N3 · Xem hết (đã lọc, cửa sổ chọn)")
e = in_window(E); e = e[e.ma_hv.isin(KEEP)]
p = pair_coverage(e)
print("  cặp mở video:", len(p), "| thiếu độ dài:", int(p.do_dai_giay.isna().sum()))
p = p.dropna(subset=["do_dai_giay"])
op = e[e.su_kien == "video_opened"].merge(V[["video", "do_dai_giay"]]).dropna(subset=["do_dai_giay"])
print(f"  Đơn vị lượt mở: {len(op)} lượt mở, {int(e[e.su_kien=='video_ended'].shape[0])} video_ended -> {e[e.su_kien=='video_ended'].shape[0]/len(op):.1%}")
print(f"  Đơn vị cặp, luật video_ended: {p.co_ended.mean():.1%} ({p.co_ended.sum()}/{len(p)})")
for t in (0.8, 0.9, 0.95):
    print(f"  Đơn vị cặp, phủ gộp ≥{t:.0%}: {(p.pct_gop>=t).mean():.1%} ({(p.pct_gop>=t).sum()})")
print(f"  Đơn vị cặp, cộng thẳng (tính trùng) ≥90%: {(p.pct_cong_thang>=0.9).mean():.1%} | cặp cộng thẳng >100%: {(p.pct_cong_thang>1.0).sum()}")
print(f"  có ended nhưng phủ <50%: {(p.co_ended & (p.pct_gop<0.5)).sum()} | phủ ≥90% nhưng không ended: {((~p.co_ended) & (p.pct_gop>=0.9)).sum()}")
bad = implausible_flush_index(e)
ps = pair_coverage(e, drop_implausible=True).dropna(subset=["do_dai_giay"])
print(f"  lần gửi phát > 2x thời gian thực +10s: {len(bad)} / {e[(e.su_kien=='video_segments_flushed')&e.cac_doan_da_xem.notna()].shape[0]}")
for t in (0.8, 0.9, 0.95):
    print(f"  CHỌN · cặp, phủ gộp, bỏ lần gửi bất thường ≥{t:.0%}: {(ps.pct_gop>=t).mean():.1%} ({(ps.pct_gop>=t).sum()}/{len(ps)})")
print(f"  video_ended nhưng phủ sạch <90%: {(ps.co_ended & (ps.pct_gop<0.9)).sum()}")
for lab, d in [("phủ gộp ≥90% (chưa bỏ bất thường)", p), ("CHỌN", ps)]:
    print(f"  người có ≥1 video xem hết · {lab}: {d[d.pct_gop>=0.9].ma_hv.nunique()} / {d.ma_hv.nunique()} người mở video")
ps.drop(columns=["doan"]).to_csv(OUT / "clean" / "pairs_video.csv", index=False)
