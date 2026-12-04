"""Tạo trang chọn nhãn A cho 30 tin phiếu tay. Mọi tin hiện ĐỦ 7 nhãn như nhau, không chọn sẵn, không gợi ý.
Trang có chữ người học -> ghi vào work/3-labeling/_private/ (đã .gitignore), chỉ mở trên máy.
Dùng: python3 make_label_tool.py [1|2]   (người 1 hoặc người 2)"""
import json, sys
from pathlib import Path
import pandas as pd
ROOT = Path(__file__).resolve().parents[2]
who = sys.argv[1] if len(sys.argv) > 1 else "1"
h = pd.read_csv(ROOT / "data" / "hand_label_sheet.csv", encoding="utf-8-sig", dtype=str).fillna("")
items = h[["stt", "ma_tin", "kieu", "agent_duoc_goi", "loi_ai_dang_duoc_tra_loi",
           "tin_truoc_cua_nguoi_hoc_trong_hoi_thoai", "cau_hoc_vien_viet"]].to_dict("records")
LABELS = [
    ("coc_loc", "0 · Không có nội dung: chào, ok, 1–2 chữ không rõ ý, gõ nhầm"),
    ("ngoai_bai", "0 · Có nội dung nhưng không để học: chuyện riêng, tán gẫu, thử phá, dò hệ thống"),
    ("bam_nut", "1 · Câu app tự điền (bôi đen slide, 'Vì sao mình chọn sai…'), hoặc chép nguyên câu gợi ý"),
    ("dap_ngan", "1 · Đáp lại AI ngắn, theo khuôn, chỉ nêu đáp án hoặc nhắc định nghĩa"),
    ("tu_hoi", "2 · Tự gõ câu hỏi về bài hoặc khoá học (ý mới, hoặc hỏi lại gần y câu cũ)"),
    ("hoi_sau", "3 · Nối lượt trước VÀ hỏi tiếp cùng ý: vì sao, ví dụ khác, nếu… thì sao, vẫn chưa hiểu"),
    ("neu_y_rieng", "4 · Nêu ý của mình có lý do, ví dụ, so sánh hoặc phản biện"),
]
html = """<!doctype html><html lang="vi"><head><meta charset="utf-8"><title>Gắn nhãn A · người __WHO__</title>
<style>
body{font:15px/1.5 system-ui,sans-serif;max-width:860px;margin:24px auto;padding:0 16px;color:#1b1b1b}
.top{position:sticky;top:0;background:#fff;padding:8px 0;border-bottom:1px solid #ddd;display:flex;gap:12px;align-items:center;z-index:2}
.card{border:1px solid #ddd;border-radius:10px;padding:14px 16px;margin:16px 0}
.card.done{border-color:#2e7d32}
.meta{color:#666;font-size:13px}.ctx{background:#f5f5f5;border-left:3px solid #999;padding:6px 10px;margin:6px 0;white-space:pre-wrap}
.msg{background:#eef4ff;border-left:3px solid #2b5fd9;padding:8px 10px;margin:8px 0;font-size:16px;white-space:pre-wrap}
.opts{display:grid;grid-template-columns:1fr;gap:6px;margin-top:8px}
label.o{display:flex;gap:8px;align-items:flex-start;border:1px solid #ddd;border-radius:8px;padding:6px 10px;cursor:pointer}
label.o:has(input:checked){border-color:#2b5fd9;background:#eef4ff}
label.o b{min-width:100px;display:inline-block}
input[type=text]{width:100%;margin-top:6px;padding:6px;border:1px solid #ccc;border-radius:6px}
button{padding:8px 14px;border-radius:8px;border:1px solid #2b5fd9;background:#2b5fd9;color:#fff;cursor:pointer}
</style></head><body>
<h2>Gắn nhãn A · Người __WHO__ · 30 tin</h2>
<p class="meta">Tự gắn, không dùng AI, không nhìn bài người kia. Mỗi tin có đủ 7 nhãn như nhau. Đọc lời AI và tin trước (nếu có) rồi mới đọc câu cần gắn. Lựa chọn tự lưu trên trình duyệt này.</p>
<div class="top"><span id="prog"></span><button onclick="exp()">Tải file nhãn (.csv)</button></div>
<div id="list"></div>
<script>
const ITEMS=__ITEMS__, LABELS=__LABELS__, KEY="nhanA_nguoi___WHO__";
let st=JSON.parse(localStorage.getItem(KEY)||"{}");
const esc=s=>s.replace(/[&<>]/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;"}[c]));
function render(){
 const L=document.getElementById("list");L.innerHTML="";
 ITEMS.forEach(it=>{
  const s=st[it.ma_tin]||{};const d=document.createElement("div");d.className="card"+(s.n?" done":"");
  let h=`<div class="meta">#${it.stt} · ${it.ma_tin} · kiểu: <b>${it.kieu}</b>${it.agent_duoc_goi?" · gửi tới: "+esc(it.agent_duoc_goi):""}</div>`;
  if(it.loi_ai_dang_duoc_tra_loi)h+=`<div class="ctx"><b>Lời AI đang được trả lời:</b> ${esc(it.loi_ai_dang_duoc_tra_loi)}</div>`;
  if(it.tin_truoc_cua_nguoi_hoc_trong_hoi_thoai)h+=`<div class="ctx"><b>Tin trước của người học:</b> ${esc(it.tin_truoc_cua_nguoi_hoc_trong_hoi_thoai)}</div>`;
  h+=`<div class="msg">${esc(it.cau_hoc_vien_viet)}</div><div class="opts">`;
  LABELS.forEach(([k,t])=>{h+=`<label class="o"><input type="radio" name="${it.ma_tin}" value="${k}" ${s.n===k?"checked":""}><span><b>${k}</b> ${esc(t)}</span></label>`});
  h+=`</div><input type="text" placeholder="Ghi chú (nếu phân vân)" value="${esc(s.g||"")}" data-id="${it.ma_tin}">`;
  d.innerHTML=h;L.appendChild(d);
 });
 L.querySelectorAll("input[type=radio]").forEach(r=>r.onchange=e=>{const id=e.target.name;st[id]={...(st[id]||{}),n:e.target.value};save();e.target.closest(".card").classList.add("done")});
 L.querySelectorAll("input[type=text]").forEach(t=>t.oninput=e=>{const id=e.target.dataset.id;st[id]={...(st[id]||{}),g:e.target.value};save()});
 prog();
}
function save(){localStorage.setItem(KEY,JSON.stringify(st));prog()}
function prog(){const n=ITEMS.filter(i=>(st[i.ma_tin]||{}).n).length;document.getElementById("prog").textContent=`Đã gắn ${n}/30`}
function exp(){const q=s=>'"'+String(s||"").replace(/"/g,'""')+'"';
 const rows=["stt,ma_tin,nhan,ghi_chu"].concat(ITEMS.map(i=>[i.stt,i.ma_tin,(st[i.ma_tin]||{}).n||"",q((st[i.ma_tin]||{}).g)].join(",")));
 const a=document.createElement("a");a.href=URL.createObjectURL(new Blob(["\\ufeff"+rows.join("\\n")],{type:"text/csv"}));a.download="nhan_nguoi___WHO__.csv";a.click()}
render();
</script></body></html>"""
html = (html.replace("__ITEMS__", json.dumps(items, ensure_ascii=False))
            .replace("__LABELS__", json.dumps(LABELS, ensure_ascii=False)).replace("__WHO__", who))
out = ROOT / "work" / "3-labeling" / "_private" / f"gan_nhan_nguoi_{who}.html"
out.write_text(html, encoding="utf-8"); print(out, len(items), "tin")
