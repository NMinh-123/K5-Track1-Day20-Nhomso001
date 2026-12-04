"""CP 4.2 · Hồ sơ đọc kỹ 1 pro user (có chữ người học -> chỉ ghi vào _private/, không commit).
Dùng: python3 pro_dossier.py HV2CCF09"""
import sys
from common import *
h = sys.argv[1]
c = C[C.ma_hv == h].sort_values("thoi_diem_vn")
e = E[E.ma_hv == h]
p = pair_coverage(e, drop_implausible=True).dropna(subset=["do_dai_giay"])
nv = NV[NV.ma_hv == h]; ne = NE[NE.ma_hv == h]
out = [f"# Hồ sơ {h} · nhóm {FLAGS.set_index('ma_hv').loc[h,'nhom_lop']}", ""]
out += ["## Video theo ngày học", p.groupby("ngay_hoc").agg(cap=("video", "size"), xem_het=("pct_gop", lambda s: int((s >= .9).sum())), pct_tb=("pct_gop", "mean")).round(2).to_string(), ""]
fl = e[e.su_kien == "video_segments_flushed"]
out += [f"Lần gửi: {len(fl)} · hidden {(fl.ly_do_ghi=='hidden').mean():.0%} · pause {(fl.ly_do_ghi=='pause').mean():.0%} · tua {int((e.su_kien=='video_seeked').sum())} · tua vượt câu hỏi {int((e.tua_qua_cau_hoi==1).sum())}", ""]
act = pd.concat([d[["thoi_diem_vn"]] for d in (S[S.ma_hv == h], e, c, nv)]).thoi_diem_vn
out += ["## Ngày và giờ hoạt động", act.dt.date.value_counts().sort_index().to_string(), "giờ: " + str(act.dt.hour.value_counts().sort_index().to_dict()), ""]
out += [f"## Sổ hiểu bài: {len(ne)} ý · mở {int((nv.su_kien=='so_hieu_bai_opened').sum())} lần", ""]
out += ["## Toàn bộ tin nhắn", ""]
for _, r in c.iterrows():
    out.append(f"### {r.ma_tin} · {r.thoi_diem_vn:%d/%m %H:%M} · ngày học {r.ngay_hoc} · giây {r.vi_tri_trong_video_giay} · {r.kenh}/{r.kieu} → {r.agent_tra_loi} · làm bài: {r.dang_lam_bai}")
    if pd.notna(r.loi_ai_dang_duoc_tra_loi): out.append(f"> Lời AI: {r.loi_ai_dang_duoc_tra_loi}")
    out.append(f"**HV:** {r.cau_hoc_vien_viet}")
    out.append(f"**AI:** {str(r.cau_ai_tra_loi)[:600]}")
    out.append("")
d = OUT / "3-labeling" / "_private"; (d / f"pro_{h}.md").write_text("\n".join(out), encoding="utf-8")
print(d / f"pro_{h}.md", len(c), "tin")
