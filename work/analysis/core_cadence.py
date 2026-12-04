"""CP 1.3–1.4 (Người 2) · Số làm căn cứ cho Core Action Card và kết luận nhịp.
Dùng luật lọc tài khoản và cửa sổ 07/10–30/11 của Người 1 (common.py).
Chạy từ work/analysis:  python core_cadence.py
"""
import pandas as pd
from common import E, C, NE, NV, S, KEEP, in_window, pair_coverage, is_button

# ---------- Card · Xem video ----------
Ek = in_window(E[E.ma_hv.isin(KEEP)])
p = pair_coverage(Ek, drop_implausible=True)
p = p[p.do_dai_giay.notna()]
print(f"Cặp người × video mở: {len(p)} · có phát > 0 giây: {(p.giay_gop > 0).sum()} · xem hết ≥ 90%: {(p.pct_gop >= .9).sum()}")

# ---------- Card · Trợ giảng AI ----------
Ck = in_window(C[C.ma_hv.isin(KEEP)])
btn = is_button(Ck.cau_hoc_vien_viet)
print(f"Tin gửi AI: {len(Ck)} · bấm nút: {btn.sum()} · trả lời bạn học AI: {(Ck.kieu == 'reply').sum()} "
      f"(từ {Ck[Ck.kieu == 'reply'].ma_hv.nunique()} người)")
r = Ck.lan_hoi_thu_ve_cung_cau
print(f"Tin hỏi lại cùng câu (lần ≥ 2): {(r >= 2).sum()} / {r.notna().sum()} tin có cột này")

# ---------- Card · Sổ hiểu bài ----------
NEk, NVk = NE[NE.ma_hv.isin(KEEP)], NV[NV.ma_hv.isin(KEEP)]
print(f"Ý đã viết: {len(NEk)} (từ {NEk.ma_hv.nunique()} người) · nhờ nhận xét ≥ 2 lần: {(NEk.so_lan_nho_nhan_xet >= 2).sum()} · có trả lời ôn tập: {NEk.tra_loi_khi_on_tap.notna().sum()}")
print(f"Người mở sổ: {NVk[NVk.su_kien == 'so_hieu_bai_opened'].ma_hv.nunique()} · người có bản được nhận xét: {NVk[NVk.su_kien == 'so_hieu_bai_reviewed'].ma_hv.nunique()}")
print("Thao tác sổ:", NVk.su_kien.value_counts().to_dict())

# ---------- Nhịp ----------
vo = Ek[Ek.su_kien == "video_opened"].copy()
vo["d"] = pd.to_datetime(vo.thoi_diem_vn.dt.date)

g = vo.groupby(["ma_hv", "ngay_hoc"]).d.nunique()
print(f"\nNgười × ngày học: {len(g)} · học trong 1 ngày lịch: {(g == 1).mean():.0%} · trong ≤ 2 ngày lịch: {(g <= 2).mean():.0%}")
h = vo.groupby(["ma_hv", "d"]).ngay_hoc.nunique()
print(f"Người × ngày lịch có mở video: {len(h)} · chỉ 1 ngày học: {(h == 1).mean():.0%} · ≥ 2 ngày học: {(h >= 2).mean():.0%}")

nov = vo[vo.d >= "2026-11-05"]  # đợt AI20K nhập lớp 05/11
peak = nov.groupby("ngay_hoc").d.agg(lambda s: s.value_counts().idxmax())
first = nov.groupby(["ma_hv", "ngay_hoc"]).d.min().reset_index()
first["lag"] = (first.d - first.ngay_hoc.map(peak)).dt.days
print(f"\nĐợt tháng 11 · ngày đầu tiên một người mở bài của ngày học N, so với ngày đỉnh của cả lớp cho ngày học N ({len(first)} cặp):")
print(f"  trước đỉnh: {(first.lag < 0).mean():.0%} · đúng ngày đỉnh: {(first.lag == 0).mean():.0%} · "
      f"1–2 ngày sau: {first.lag.between(1, 2).mean():.0%} · > 2 ngày sau: {(first.lag > 2).mean():.0%}")
print("  Ngày đỉnh theo ngày học:", {k: v.strftime('%d/%m') for k, v in peak.items()})

ev = in_window(pd.concat([d[d.ma_hv.isin(KEEP)][["ma_hv", "thoi_diem_vn"]] for d in (S, E, C, NV)]))
ev["d"] = pd.to_datetime(ev.thoi_diem_vn.dt.date)
dau = ev.groupby("d").ma_hv.nunique()["2026-11-09":"2026-11-29"]
thu = ["T2", "T3", "T4", "T5", "T6", "T7", "CN"]
print("\nDAU trung bình theo thứ, 09–29/11:", {thu[k]: int(v) for k, v in dau.groupby(dau.index.day_of_week).mean().round().items()})
