"""Chặng 2 (Người 2) · Bộ metric, ngã rẽ N4–N5, bảng Sổ hiểu bài, số cho thẻ KPI.
Dùng luật lọc (KEEP), cửa sổ 07/10–30/11 và luật xem hết N3 của Người 1 (common.py).
Chạy từ work/analysis:  python n2_metrics.py
Ra: work/dashboard/data/B3_so_hieu_bai_theo_ngay.csv, A_kpi.csv, A_north_star_theo_tuan.csv, N5_quay_lai.csv (chỉ số đếm).
"""
import json
import numpy as np
import pandas as pd
from common import L, S, E, C, NE, NV, KEEP, FLAGS, in_window, pair_coverage, is_button, OUT

DD = OUT / "dashboard" / "data"
LAUNCH = pd.Timestamp("2026-11-17")
NOV = pd.Timestamp("2026-11-05")     # đợt AI20K nhập lớp
R = {}

# ---------- nền: người hoạt động (N2 của Người 1) ----------
src = {"02": S, "04": E, "05": C, "08": NV}
tr = in_window(pd.concat([d[d.ma_hv.isin(KEEP)][["ma_hv", "thoi_diem_vn"]].assign(f=k) for k, d in src.items()]))
tr["d"] = tr.thoi_diem_vn.dt.normalize()
ACTIVE = set(tr.ma_hv)
R["active"] = len(ACTIVE)
R["accounts_kept"] = len(KEEP)

# ---------- video: cặp, xem hết (N3) ----------
e = in_window(E[E.ma_hv.isin(KEEP)])
p = pair_coverage(e, drop_implausible=True)
p = p[p.do_dai_giay.notna()].copy()
p["het"] = p.pct_gop >= .9
R["pairs"], R["pairs_done"] = len(p), int(p.het.sum())
viewers = set(p.ma_hv)
R["viewers"], R["viewers_done1"] = len(viewers), p[p.het].ma_hv.nunique()

# ---------- chat: tự viết / trả lời bạn AI ----------
c = in_window(C[C.ma_hv.isin(KEEP)]).copy()
c["nut"] = is_button(c.cau_hoc_vien_viet)
c["tu_xu_ly"] = (~c.nut) & c.kieu.isin(["question", "mention", "reply"])   # tin tự viết, kể cả trả lời bạn AI
R["msgs"], R["msgs_btn"] = len(c), int(c.nut.sum())
R["ai_users_self"] = c[c.tu_xu_ly].ma_hv.nunique()
R["ai_users_any"] = c.ma_hv.nunique()

# ---------- core action theo cặp người × ngày học ----------
# xong = xem hết >= 1 video của ngày học N  VÀ  >= 1 tin tự viết / trả lời gắn ngày học N
v_done = p[p.het].groupby(["ma_hv", "ngay_hoc"]).size().rename("video_het")
first_done = e[e.su_kien == "video_segments_flushed"].merge(p[p.het][["ma_hv", "video"]]).groupby(["ma_hv", "ngay_hoc"]).thoi_diem_vn.min()
c_self = c[c.tu_xu_ly].groupby(["ma_hv", "ngay_hoc"]).thoi_diem_vn.min().rename("tin_dau")
started = p[p.giay_gop > 0].groupby(["ma_hv", "ngay_hoc"]).size().rename("co_phat")
ca = pd.concat([started, v_done, c_self], axis=1)
ca["core"] = ca.video_het.notna() & ca.tin_dau.notna()
ca["t_core"] = pd.concat([first_done.rename("a"), ca.tin_dau.rename("b")], axis=1).max(axis=1)
ca = ca.reset_index()
R["pn_started"] = int(ca.co_phat.notna().sum())
R["pn_video_done"] = int(ca.video_het.notna().sum())
R["pn_core"] = int(ca.core.sum())
R["people_core"] = ca[ca.core].ma_hv.nunique()

# North Star theo tuần (tuần của lúc hoàn thành)
ns = ca[ca.core].assign(w=lambda x: x.t_core.dt.to_period("W-SUN"))
nsw = ns.groupby("w").agg(cap_nguoi_ngay_hoc=("ma_hv", "size"), so_nguoi=("ma_hv", "nunique"))
act_w = tr.assign(w=tr.thoi_diem_vn.dt.to_period("W-SUN")).groupby("w").ma_hv.nunique().rename("nguoi_hoat_dong")
nsw = nsw.join(act_w, how="right").fillna(0).astype(int)
nsw["pct_nguoi"] = (nsw.so_nguoi / nsw.nguoi_hoat_dong * 100).round(1)
nsw.index = nsw.index.astype(str)
nsw.to_csv(DD / "A_north_star_theo_tuan.csv")
print("North Star theo tuần:\n", nsw.to_string())

# đúng hạn (đợt tháng 11): hoàn thành <= ngày đỉnh của lớp + 2
vo = e[(e.su_kien == "video_opened") & (e.thoi_diem_vn >= NOV)].assign(d=lambda x: x.thoi_diem_vn.dt.normalize())
peak = vo.groupby("ngay_hoc").d.agg(lambda s: s.value_counts().idxmax())
nov_core = ca[ca.core & (ca.t_core >= NOV)].copy()
nov_core["han"] = nov_core.ngay_hoc.map(peak) + pd.Timedelta(days=3)
R["nov_core"], R["nov_core_ontime"] = len(nov_core), int((nov_core.t_core < nov_core.han).sum())

# ---------- Activation ----------
# bắt đầu = ngày đầu tiên có dấu vết trong cửa sổ (không dùng ngay_tao_tai_khoan: tạo hàng loạt)
start = tr.groupby("ma_hv").d.min().rename("start")
act = ca[ca.core].groupby("ma_hv").t_core.min().rename("t_act")
vd = p[p.het].merge(first_done.rename("t").reset_index(), on=["ma_hv", "ngay_hoc"]).groupby("ma_hv").t.min().rename("t_video")
a = pd.concat([start, act, vd], axis=1)
a = a[a.start.notna()]
a = a[a.start <= pd.Timestamp("2026-11-23")]           # đủ 7 ngày quan sát trước 30/11
for k, col in (("act7_core", "t_act"), ("act7_video", "t_video")):
    R[k] = int(((a[col] - a.start).dt.days.between(0, 6)).sum())
R["act_cohort"] = len(a)

# ---------- Engagement: số ngày học đã học xong (video) mỗi người xem video ----------
nd = ca[ca.video_het.notna()].groupby("ma_hv").size()
R["eng_days_done_median_viewers"] = float(nd.reindex(list(viewers)).fillna(0).median())
R["eng_days_done_mean_viewers"] = round(float(nd.reindex(list(viewers)).fillna(0).mean()), 2)
feat = pd.DataFrame(index=sorted(ACTIVE))
feat["video"] = feat.index.isin(p[p.giay_gop > 0].ma_hv)
feat["ai"] = feat.index.isin(c[c.tu_xu_ly].ma_hv)
feat["so"] = feat.index.isin(NE[NE.ma_hv.isin(KEEP)].ma_hv)
R["breadth"] = feat.sum(axis=1).value_counts().sort_index().to_dict()

# ---------- Retention theo nhịp ngày học (đợt tháng 11) ----------
# ai: người đợt tháng 11 (dấu vết đầu tiên >= 05/11) có học (phát video >0s hoặc tin tự viết) ngày học 1–5
# kỳ: khối 5 ngày học: kỳ 0 = 1–5, kỳ 1 = 6–10, kỳ 2 = 11–15
first_all = in_window(pd.concat([d[d.ma_hv.isin(KEEP)][["ma_hv", "thoi_diem_vn"]] for d in src.values()])).groupby("ma_hv").thoi_diem_vn.min()
nov_people = set(first_all[first_all >= NOV].index)
hoc = pd.concat([p[p.giay_gop > 0][["ma_hv", "ngay_hoc"]], c[c.tu_xu_ly][["ma_hv", "ngay_hoc"]]]).drop_duplicates()
hoc = hoc[hoc.ma_hv.isin(nov_people) & hoc.ngay_hoc.between(1, 15)]
hoc["ky"] = (hoc.ngay_hoc - 1) // 5
cohort = set(hoc[hoc.ky == 0].ma_hv)
R["ret_cohort"] = len(cohort)
for k in (1, 2):
    R[f"ret_ky{k}"] = len(set(hoc[hoc.ky == k].ma_hv) & cohort)

# ---------- N5 · Quay lại: phiên hay ngày ----------
ss = in_window(S[(S.su_kien == "session_started") & S.ma_hv.isin(KEEP)])
n_sess = ss.groupby("ma_hv").size().reindex(sorted(ACTIVE)).fillna(0)
n_days = tr.groupby("ma_hv").d.nunique().reindex(sorted(ACTIVE))
n_sess_days = ss.assign(d=ss.thoi_diem_vn.dt.normalize()).groupby("ma_hv").d.nunique().reindex(sorted(ACTIVE)).fillna(0)
R["n5_ret_sess2"] = int((n_sess >= 2).sum())
R["n5_ret_days2"] = int((n_days >= 2).sum())
R["n5_ret_sessday2"] = int((n_sess_days >= 2).sum())
R["n5_has_session"] = int((n_sess > 0).sum())
both = pd.DataFrame({"phien": n_sess, "ngay": n_days})
R["n5_sess_ge2_but_1day"] = int(((both.phien >= 2) & (both.ngay == 1)).sum())
R["n5_days_ge2_no_sess2"] = int(((both.ngay >= 2) & (both.phien < 2)).sum())
# phiên cùng một ngày: nhiều phiên trong 1 ngày
spd = ss.assign(d=ss.thoi_diem_vn.dt.normalize()).groupby(["ma_hv", "d"]).size()
R["n5_sess_per_day_median"] = float(spd.median()); R["n5_sess_per_day_p90"] = float(spd.quantile(.9))
# retention kỳ 1 theo hai cách đếm, cho cohort đợt 11: quay lại = có phiên / có ngày hoạt động trong tuần kế tiếp sau tuần đầu
fw = tr[tr.ma_hv.isin(nov_people)].groupby("ma_hv").d.min()
def ret_next_week(df, col="d"):
    x = df[df.ma_hv.isin(nov_people)].merge(fw.rename("d0"), left_on="ma_hv", right_index=True)
    dd = (x[col] - x.d0).dt.days
    return x[dd.between(7, 13)].ma_hv.nunique()
R["n5_cohort_week"] = int((fw <= pd.Timestamp("2026-11-17")).sum())
eligible = set(fw[fw <= pd.Timestamp("2026-11-17")].index)
R["n5_ret_w1_days"] = len({h for h in eligible} & set(tr[tr.ma_hv.isin(eligible)].merge(fw.rename("d0"), left_on="ma_hv", right_index=True).pipe(lambda x: x[(x.d - x.d0).dt.days.between(7, 13)]).ma_hv))
sx = ss.assign(d=ss.thoi_diem_vn.dt.normalize())
R["n5_ret_w1_sess"] = len(set(sx[sx.ma_hv.isin(eligible)].merge(fw.rename("d0"), left_on="ma_hv", right_index=True).pipe(lambda x: x[(x.d - x.d0).dt.days.between(7, 13)]).ma_hv))
pd.DataFrame([
    {"cach_dem": "ngay_hoat_dong (chọn)", "nguoi_co_quay_lai_ge2": R["n5_ret_days2"], "mau_so": R["active"]},
    {"cach_dem": "session_started", "nguoi_co_quay_lai_ge2": R["n5_ret_sess2"], "mau_so": R["active"]},
]).to_csv(DD / "N5_quay_lai.csv", index=False)

# ---------- N4 · Sổ hiểu bài ----------
nv = NV[NV.ma_hv.isin(KEEP)]
ne = NE[NE.ma_hv.isin(KEEP)]
open_u = set(nv[nv.su_kien == "so_hieu_bai_opened"].ma_hv)
write_u = set(ne.ma_hv) | set(nv[nv.su_kien == "so_hieu_bai_reviewed"].ma_hv)
rev_u = set(nv[nv.su_kien == "so_hieu_bai_reviewed"].ma_hv)
rewrite_u = set(nv[(nv.su_kien == "so_hieu_bai_reviewed") & (nv.lan_nho_nhan_xet >= 2)].ma_hv)
active_post = set(tr[tr.thoi_diem_vn >= LAUNCH].ma_hv)
R.update(nb_open=len(open_u), nb_write=len(write_u), nb_rev=len(rev_u), nb_rewrite=len(rewrite_u),
         active_post=len(active_post), nb_open_in_post=len(open_u & active_post), nb_write_in_post=len(write_u & active_post))
# người hoạt động từ 17/11 mà có xem video ngày học có sổ? -> không có cột nối ngày học; bỏ
nvd = nv.assign(d=nv.thoi_diem_vn.dt.normalize())
day = pd.DataFrame({
    "nguoi_hoat_dong": tr[tr.thoi_diem_vn >= LAUNCH].groupby("d").ma_hv.nunique(),
    "nguoi_mo_so": nvd[nvd.su_kien == "so_hieu_bai_opened"].groupby("d").ma_hv.nunique(),
    "nguoi_duoc_nhan_xet": nvd[nvd.su_kien == "so_hieu_bai_reviewed"].groupby("d").ma_hv.nunique(),
    "nguoi_viet_lai_sau_nhan_xet": nvd[(nvd.su_kien == "so_hieu_bai_reviewed") & (nvd.lan_nho_nhan_xet >= 2)].groupby("d").ma_hv.nunique(),
}).fillna(0).astype(int)
day.index = day.index.strftime("%Y-%m-%d"); day.index.name = "ngay"
day.to_csv(DD / "B3_so_hieu_bai_theo_ngay.csv")
print("\nSổ theo ngày:\n", day.to_string())
R["nb_peak_day"] = day.nguoi_mo_so.idxmax(); R["nb_peak_open"] = int(day.nguoi_mo_so.max())
R["nb_open_events"] = int((nv.su_kien == "so_hieu_bai_opened").sum())

# Sổ: người viết sổ có học xong nhiều hơn? (giả thuyết 3) — chỉ người hoạt động từ 17/11
post_p = p[p.ma_hv.isin(active_post)]
g = post_p.assign(viet=post_p.ma_hv.isin(write_u), mo=post_p.ma_hv.isin(open_u)).groupby(["viet", "mo"]).het.agg(["size", "mean"])
print("\n% cặp xem hết theo dùng sổ (người hoạt động từ 17/11):\n", g)
R["h3"] = {f"viet={k[0]},mo={k[1]}": [int(v["size"]), round(v["mean"] * 100, 1)] for k, v in g.iterrows()}

# ---------- giả thuyết 1: trả lời bạn AI -> xem hết nhiều hơn ----------
reply_u = set(c[c.kieu == "reply"].ma_hv)
self_u = set(c[c.tu_xu_ly].ma_hv)
grp = np.where(p.ma_hv.isin(reply_u), "tra_loi_ban_AI", np.where(p.ma_hv.isin(self_u), "chi_tu_hoi", "khong_tu_viet"))
h1 = p.groupby(grp).agg(cap=("het", "size"), nguoi=("ma_hv", "nunique"), pct=("het", "mean"))
h1["pct"] = (h1.pct * 100).round(1)
print("\nGiả thuyết 1:\n", h1)
R["h1"] = h1.to_dict("index")

# ---------- giả thuyết 2: bấm nút vs tự viết theo ngày học / vị trí 0 ----------
c["vt0"] = c.vi_tri_trong_video_giay.eq(0)
R["h2_self_pos0"] = [int((c.tu_xu_ly & c.vt0).sum()), int(c.tu_xu_ly.sum())]
# người chỉ bấm nút, chưa từng tự viết
btn_u = set(c[c.nut].ma_hv)
R["btn_only_users"] = len(btn_u - self_u); R["btn_users"] = len(btn_u)
# bấm nút có dẫn tới tự viết sau đó không
cc = c.sort_values("thoi_diem_vn")
firstbtn = cc[cc.nut].groupby("ma_hv").thoi_diem_vn.min()
after = cc[cc.tu_xu_ly].merge(firstbtn.rename("tb"), left_on="ma_hv", right_index=True)
R["btn_then_self"] = after[after.thoi_diem_vn > after.tb].ma_hv.nunique()

# guardrail: tỷ lệ tin bấm nút theo tuần, và hỏi lại cùng câu
R["repeat_q"] = [int((c.lan_hoi_thu_ve_cung_cau >= 2).sum()), int(c.lan_hoi_thu_ve_cung_cau.notna().sum())]
R["lat_p90_s"] = round(float(c.do_tre_ms.quantile(.9) / 1000), 1)
R["lat_med_s"] = round(float(c.do_tre_ms.median() / 1000), 1)

json.dump(R, open(DD.parent.parent / "analysis" / "n2_numbers.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1, default=str)
print("\n", json.dumps(R, ensure_ascii=False, indent=1, default=str))
