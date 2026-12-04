"""CP 2.5 (Người 2) · Dựng dashboard từ bảng tổng hợp trong work/dashboard/data/ và n2_numbers.json.
Chạy sau dashboard_tables.py (Người 1), n2_metrics.py và segments.py:  python n2_dashboard.py  (từ work/analysis)
Ra: work/dashboard/dashboard.png, work/dashboard/dashboard.html. Chỉ có số đã tổng hợp, không có chữ người học.
"""
import base64, io, json
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

W = Path(__file__).resolve().parents[1]
DD = W / "dashboard" / "data"
R = json.load(open(W / "analysis" / "n2_numbers.json", encoding="utf-8"))
b1 = pd.read_csv(DD / "B1_video_giu_chan.csv")
b2 = pd.read_csv(DD / "B2_ai_vi_tri_theo_ngay_hoc.csv")
b3 = pd.read_csv(DD / "B3_so_hieu_bai_theo_ngay.csv")
nsw = pd.read_csv(DD / "A_north_star_theo_tuan.csv")
seg = pd.read_csv(DD / "C_phan_nhom.csv")

INK, MUTED, BLUE, ORANGE, GREEN, GREY, AQUA = "#1f2933", "#6b7280", "#2563eb", "#ea580c", "#16a34a", "#d1d5db", "#0891b2"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10, "axes.spines.top": False, "axes.spines.right": False,
                     "axes.edgecolor": GREY, "axes.labelcolor": MUTED, "xtick.color": MUTED, "ytick.color": MUTED})
pct = lambda a, b: f"{a / b * 100:.1f}".replace(".", ",") + "%"
n = lambda x: f"{x:,}".replace(",", ".")

wk = nsw.set_index("w")
w2, w1 = wk.loc["2026-11-16/2026-11-22"], wk.loc["2026-11-09/2026-11-15"]
cards = [
    ("North Star · học xong bài của một ngày học", f"{int(w2.so_nguoi)} người",
     f"tuần 16–22/11 = {w2.pct_nguoi:.1f}% người hoạt động tuần đó (tuần 9–15/11: {w1.pct_nguoi:.1f}%)\n"
     f"xong = xem hết ≥1 video của ngày học N + ≥1 tin tự viết/trả lời bạn AI ở ngày học N", "outcome"),
    ("Xem hết video", pct(R["pairs_done"], R["pairs"]),
     f"{n(R['pairs_done'])}/{n(R['pairs'])} cặp người × video đã mở · phát ≥90% độ dài, gộp trùng,\nbỏ lần gửi bị nhảy (luật N3) · dùng video_ended sẽ ra 40,1%", "outcome"),
    ("Activation trong 7 ngày", pct(R["act7_core"], R["act_cohort"]),
     f"{R['act7_core']}/{R['act_cohort']} người: học xong ≥1 ngày học trong 7 ngày từ dấu vết đầu tiên\n(chỉ xem hết video, chưa tự xử lý: {pct(R['act7_video'], R['act_cohort'])}) · bắt đầu ≤ 23/11", "outcome"),
    ("Quay lại kỳ 1 (ngày học 6–10)", pct(R["ret_ky1"], R["ret_cohort"]),
     f"{R['ret_ky1']}/{R['ret_cohort']} người đợt 11 đã học ngày học 1–5 · kỳ 2 (ngày học 11–15): {pct(R['ret_ky2'], R['ret_cohort'])}\nhọc = phát video >0s hoặc tự viết tin ở ngày học đó", "outcome"),
    ("Dùng trợ giảng AI (tự viết)", pct(R["ai_users_self"], R["active"]),
     f"{R['ai_users_self']}/{R['active']} người hoạt động 07/10–30/11 · KHÔNG tính tin bấm nút\n(tính cả nút: {pct(R['ai_users_any'], R['active'])})", "output"),
    ("Canh chừng · tin bấm nút", pct(R["msgs_btn"], R["msgs"]),
     f"{R['msgs_btn']}/{n(R['msgs'])} tin gửi AI là câu app tự điền · hỏi lại cùng câu: {R['repeat_q'][0]}/{R['repeat_q'][1]}\nđẩy North Star bằng nút sẽ làm số này tăng mà người học không chủ động hơn", "guardrail"),
]

fig = plt.figure(figsize=(16, 21))
fig.text(0.02, 0.985, "Preclass · Người học có học xong bài trước buổi lớp không, và AI có giúp không?", fontsize=15, color=INK, weight="bold")
fig.text(0.02, 0.973, f"Đã lọc dev, labcoach-k3, (không ghi), HVEDABCD · cửa sổ 07/10–30/11/2026 · {R['active']} người hoạt động / {n(R['accounts_kept'])} tài khoản giữ lại",
         fontsize=10, color=MUTED)
fig.text(0.02, 0.955, "A · Tổng quan", fontsize=13, weight="bold", color=INK)
for i, (t, v, d, kind) in enumerate(cards):
    x, y = 0.02 + (i % 3) * 0.327, 0.865 - (i // 3) * 0.088
    ax = fig.add_axes([x, y, 0.31, 0.08]); ax.axis("off")
    ax.add_patch(plt.Rectangle((0, 0), 1, 1, transform=ax.transAxes, fc="#f8fafc", ec=GREY))
    col = {"outcome": GREEN, "output": BLUE, "guardrail": ORANGE}[kind]
    ax.text(0.03, 0.80, t, fontsize=10.5, color=MUTED, transform=ax.transAxes)
    ax.text(0.97, 0.80, kind, fontsize=9, color=col, ha="right", transform=ax.transAxes, weight="bold")
    ax.text(0.03, 0.42, v, fontsize=22, color=INK, weight="bold", transform=ax.transAxes)
    ax.text(0.03, 0.05, d, fontsize=7.4, color=MUTED, transform=ax.transAxes)

# North Star theo tuần
ax = fig.add_axes([0.05, 0.69, 0.92, 0.075])
z = nsw[nsw.w >= "2026-11-02"]
lab = [w[5:10].replace("-", "/")[::-1] for w in z.w]
lab = [f"{w[8:10]}/{w[5:7]}" for w in z.w]
ax.bar(lab, z.pct_nguoi, color=GREEN, width=.55)
for i, (p_, s, a) in enumerate(zip(z.pct_nguoi, z.so_nguoi, z.nguoi_hoat_dong)):
    ax.text(i, p_ + .6, f"{p_:.1f}% ({s}/{a})", ha="center", fontsize=8.5, color=INK)
ax.set_ylim(0, 25); ax.set_ylabel("% người hoạt động")
ax.set_title("North Star theo tuần (tuần bắt đầu): % người hoạt động có học xong ≥1 ngày học trong tuần", loc="left", fontsize=10.5, color=INK)

fig.text(0.02, 0.655, "B · Theo tính năng", fontsize=13, weight="bold", color=INK)
# B1 video
ax = fig.add_axes([0.05, 0.455, 0.42, 0.17])
ax.plot(b1.moc_pct, b1.ty_le * 100, color=BLUE, lw=2.2, marker="o", ms=3)
ax.set_ylim(50, 100); ax.set_xlabel("% độ dài video"); ax.set_ylabel("% cặp còn xem tới mốc")
ax.set_title(f"Video · người học bỏ dở ở đâu? (mẫu số {n(int(b1.mau_so[0]))} cặp có phát ≥1 giây)", loc="left", fontsize=10.5, color=INK)
y10 = b1.set_index("moc_pct").ty_le
ax.annotate(f"tụt mạnh nhất ở 10% đầu: {y10[0]*100:.0f}% → {y10[10]*100:.0f}%", xy=(10, y10[10] * 100), xytext=(22, 92), fontsize=8.5, color=ORANGE,
            arrowprops=dict(arrowstyle="->", color=ORANGE))
ax.text(0, 52, f"Chưa tính {n(R['pairs'] - int(b1.mau_so[0]))} cặp mở mà không phát giây nào ({pct(R['pairs'] - int(b1.mau_so[0]), R['pairs'])} cặp mở)", fontsize=8.5, color=MUTED)
# B2 AI vị trí
ax = fig.add_axes([0.55, 0.455, 0.42, 0.17])
q = b2[b2.bin_30s > 0]
cols = {"tu_viet": BLUE, "bam_nut": ORANGE, "tra_loi_ban_AI": GREEN}
off = {"tu_viet": 0, "bam_nut": .25, "tra_loi_ban_AI": -.25}
names = {"tu_viet": "tự viết", "bam_nut": "bấm nút", "tra_loi_ban_AI": "trả lời bạn AI"}
for k, g in q.groupby("loai"):
    ax.scatter(g.bin_30s + 15, g.ngay_hoc + off[k], s=g.so_tin * 9, alpha=.5, color=cols[k], label=names[k], edgecolors="none")
ax.invert_yaxis(); ax.set_xlabel("vị trí trong video khi gửi (giây, khung 30s)"); ax.set_ylabel("ngày học")
ax.legend(fontsize=8, frameon=False, loc="lower right", markerscale=.6)
z0 = b2[b2.bin_30s == 0].so_tin.sum()
ax.set_title(f"Trợ giảng AI · hỏi ở đoạn nào? (chấm to = nhiều tin; bỏ {z0} tin ở khung 0–30s)", loc="left", fontsize=10.5, color=INK)
# B3 sổ: phễu + theo ngày
ax = fig.add_axes([0.17, 0.25, 0.30, 0.15])
f = [R["active_post"], R["nb_open"], R["nb_write"], R["nb_rev"], R["nb_rewrite"]]
nm = ["hoạt động từ 17/11", "mở tab sổ", "viết ≥1 ý", "được Snoop nhận xét", "viết lại sau nhận xét"]
ax.barh(nm, f, color=[GREY, BLUE, GREEN, GREEN, GREEN]); ax.invert_yaxis()
for i, v in enumerate(f):
    ax.text(v + 3, i, f"{v} ({pct(v, f[0])})", va="center", fontsize=8.5, color=INK)
ax.set_xlim(0, 380)
ax.set_title("Sổ hiểu bài · ai dùng, dùng tới đâu? (mẫu số: người hoạt động từ 17/11)", loc="left", fontsize=10.5, color=INK)
ax = fig.add_axes([0.55, 0.25, 0.42, 0.15])
x = pd.to_datetime(b3.ngay).dt.strftime("%d/%m")
ax.plot(x, b3.nguoi_mo_so, color=BLUE, marker="o", ms=3, label="mở sổ")
ax.plot(x, b3.nguoi_duoc_nhan_xet, color=GREEN, marker="o", ms=3, label="được nhận xét")
ax.plot(x, b3.nguoi_viet_lai_sau_nhan_xet, color=ORANGE, marker="o", ms=3, label="viết lại sau nhận xét")
ax.tick_params(axis="x", labelsize=7.5, rotation=45); ax.legend(fontsize=8, frameon=False); ax.set_ylabel("số người")
ax.set_title("Sổ hiểu bài · từng ngày từ 17/11 (đỉnh 27/11: 45 người mở, 9 được nhận xét)", loc="left", fontsize=10.5, color=INK)

fig.text(0.02, 0.19, f"C · Phân nhóm người dùng (Chặng 4 · mẫu số {R['active']} người hoạt động)", fontsize=13, weight="bold", color=INK)
ax = fig.add_axes([0.02, 0.07, 0.96, 0.10]); ax.axis("off")
t = seg.copy()
t["nhom"] = t.nhom.map({"1_ghe_qua": "Ghé qua (≤ 2 ngày)", "2_hoc_deu": "Học đều (≥ 3 ngày)", "3_chu_dong": "Học chủ động (pro user)"})
t = t[["nhom", "so_nguoi", "pct_nguoi_hd", "video_xem_het_tb", "pct_cap_xem_het", "pct_co_bam_nut", "pct_mo_so", "pct_lan_gui_hidden"]]
t.columns = ["Nhóm", "Số người", "% người HĐ", "Video xem hết / người", "% cặp xem hết", "% có dùng nút hỏi", "% từng mở sổ", "% lần gửi video là hidden"]
tb = ax.table(cellText=t.values, colLabels=t.columns, loc="center", cellLoc="center")
tb.auto_set_font_size(False); tb.set_fontsize(9.5); tb.scale(1, 1.8)
fig.text(0.02, 0.045, "Nguồn: work/dashboard/data/*.csv (Người 1: B1, B2, C · Người 2: A, B3) · code: dashboard_tables.py, n2_metrics.py, segments.py, n2_dashboard.py",
         fontsize=8.5, color=MUTED)

out = W / "dashboard"
fig.savefig(out / "dashboard.png", dpi=110)
buf = io.BytesIO(); fig.savefig(buf, format="png", dpi=110)
img = base64.b64encode(buf.getvalue()).decode()
kpi = pd.DataFrame([{"the": c[0], "con_so": c[1], "dinh_nghia_va_mau_so": c[2].replace("\n", " "), "loai": c[3]} for c in cards])
kpi.to_csv(DD / "A_kpi.csv", index=False)
html = f"""<!DOCTYPE html><html lang="vi"><head><meta charset="utf-8"><title>Preclass · dashboard</title>
<style>body{{font-family:system-ui,sans-serif;max-width:1240px;margin:24px auto;color:#1f2933}} table{{border-collapse:collapse;margin:8px 0 24px}} td,th{{border:1px solid #d1d5db;padding:4px 8px;font-size:13px}}</style></head><body>
<h1>Preclass · dashboard</h1><p>Chỉ chứa bảng đã tổng hợp (số đếm), không có data gốc hay chữ người học. Định nghĩa từng số: <code>work/2-metrics-dashboard.md</code>.</p>
<img src="data:image/png;base64,{img}" style="width:100%">
<h2>A · Thẻ KPI</h2>{kpi.to_html(index=False)}
<h2>A · North Star theo tuần</h2>{nsw.to_html(index=False)}
<h2>B1 · Đường giữ chân video</h2>{b1.to_html(index=False)}
<h2>B3 · Sổ hiểu bài theo ngày</h2>{b3.to_html(index=False)}
<h2>C · Phân nhóm</h2>{seg.to_html(index=False)}
</body></html>"""
(out / "dashboard.html").write_text(html, encoding="utf-8")
print("ok")
