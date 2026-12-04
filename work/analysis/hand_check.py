"""CP 2.4 · Chọn ngẫu nhiên 10 cặp người × video (seed 20), in toàn bộ dấu vết để KIỂM TAY. Không chứa chữ người học."""
from common import *
SEED = 20
e = in_window(E); e = e[e.ma_hv.isin(KEEP)]
p = pair_coverage(e).dropna(subset=["do_dai_giay"])
ps = pair_coverage(e, drop_implausible=True)[["ma_hv","video","pct_gop"]].rename(columns={"pct_gop":"pct_sach"})
p = p.merge(ps, how="left")
BAD = set(implausible_flush_index(e))
s = p.sample(10, random_state=SEED).reset_index(drop=True)
lines = ["# Phiếu kiểm tay 10 cặp người × video (CP 2.4)", "",
         f"Chọn ngẫu nhiên 10 cặp từ {len(p)} cặp (đã lọc, cửa sổ 07/10–30/11, bỏ video thiếu độ dài), `pandas.sample(random_state={SEED})`.",
         "Luật đang kiểm: **xem hết = phần video đã phát, gộp đoạn trùng, bỏ lần gửi khai phát nhiều hơn 2 lần thời gian thực trôi qua (+10s), ≥ 90% độ dài**. Dòng có ⚠ là lần gửi bị luật bỏ.",
         "Cách kiểm tay: đọc từng dòng, tự vẽ các đoạn đã xem lên trục 0 → độ dài, rồi kết luận *trước khi* nhìn cột 'Luật nói'.", ""]
for i, r in s.iterrows():
    g = e[(e.ma_hv == r.ma_hv) & (e.video == r.video)].sort_values("thoi_diem_vn")
    lines += [f"## {i+1}. `{r.ma_hv}` × `{r.video}` · độ dài {r.do_dai_giay:.0f}s", "",
              "| Thời điểm | Sự kiện | Chi tiết |", "|---|---|---|"]
    for _, x in g.iterrows():
        if x.su_kien == "video_opened": d = f"mở từ giây {x.mo_tu_giay:g}"
        elif x.su_kien == "video_segments_flushed":
            d = f"đoạn: {x.cac_doan_da_xem if pd.notna(x.cac_doan_da_xem) else '(trống)'} · lý do: {x.ly_do_ghi} · tốc độ {x.toc_do_phat:g}" if pd.notna(x.toc_do_phat) else f"đoạn: {x.cac_doan_da_xem} · lý do: {x.ly_do_ghi}"
        elif x.su_kien == "video_seeked": d = f"tua {x.tua_tu_giay:g} → {x.tua_den_giay:g}" + (" (vượt câu hỏi)" if x.tua_qua_cau_hoi == 1 else "")
        else: d = ""
        lines.append(f"| {x.thoi_diem_vn:%d/%m %H:%M:%S} | {x.su_kien} | {d}{' ⚠ bị bỏ' if x.name in BAD else ''} |")
    lines += ["", f"- Luật nói: phủ sạch **{r.pct_sach:.0%}** (chưa bỏ bất thường {r.pct_gop:.0%}, cộng thẳng {r.pct_cong_thang:.0%}), video_ended: {'có' if r.co_ended else 'không'} → **{'XEM HẾT' if r.pct_sach>=0.9 else 'chưa hết'}**",
              "- Kiểm tay kết luận: ……  · Khớp luật: ……", ""]
(OUT / "analysis" / "kiem_tay_10.md").write_text("\n".join(lines), encoding="utf-8")
print(s[["ma_hv", "video", "do_dai_giay", "pct_gop", "pct_sach", "pct_cong_thang", "co_ended"]].round(2).to_string())
