# -*- coding: utf-8 -*-
"""Chặng 4 · Bước 1 · Phân nhóm người dùng và phân tích ngưỡng.
Chạy từ gốc repo: python3 work/analysis/segments_explore.py
Ra: work/analysis/out/seg/*.csv (chỉ bảng tổng hợp, không có mã người học, không có chữ người học).
"""
import os, re
import numpy as np
import pandas as pd

D, OUT = 'data/', 'work/analysis/out/seg/'
os.makedirs(OUT, exist_ok=True)
rd = lambda f, **k: pd.read_csv(D + f, encoding='utf-8-sig', **k)
L = rd('01_learners.csv')
keep = set(L[~L.nhom_lop.isin(['dev', 'labcoach-k3', '(không ghi)'])].ma_hv)
W0, W1 = pd.Timestamp('2026-10-07'), pd.Timestamp('2026-12-01')

frames = []
for f in ['02_app_sessions', '04_video_events', '05_tutor_chat', '06_ai_classmate_messages', '08_notebook_events']:
    d = rd(f + '.csv', usecols=['ma_hv', 'thoi_diem_vn'], parse_dates=['thoi_diem_vn'])
    frames.append(d)
T = pd.concat(frames)
T = T[T.ma_hv.isin(keep) & (T.thoi_diem_vn >= W0) & (T.thoi_diem_vn < W1)]
users = sorted(set(T.ma_hv))
U = pd.DataFrame(index=users)
U['so_ngay'] = T.groupby('ma_hv').thoi_diem_vn.apply(lambda s: s.dt.normalize().nunique())
U['so_tuan'] = T.groupby('ma_hv').thoi_diem_vn.apply(lambda s: s.dt.to_period('W-SUN').nunique())

# video: xem hết theo luật Chặng 2 (>=90% độ dài đã phát, gộp đoạn trùng, cộng mọi lần mở)
V = rd('04_video_events.csv')
V = V[V.ma_hv.isin(keep)]
dur = rd('03_videos.csv').set_index('video').do_dai_giay


def segs(s):
    if pd.isna(s):
        return []
    o = []
    for p in str(s).split(';'):
        m = re.match(r'^(-?[\d.]+)-([\d.]+)$', p.strip())
        if m and float(m.group(2)) > float(m.group(1)):
            o.append((float(m.group(1)), float(m.group(2))))
    return o


def ulen(ss):
    if not ss:
        return 0.0
    ss = sorted(ss); t = 0.0; a, b = ss[0]
    for x, y in ss[1:]:
        if x <= b:
            b = max(b, y)
        else:
            t += b - a; a, b = x, y
    return t + b - a


V['sg'] = V.cac_doan_da_xem.map(segs)
V['sg_hidden'] = V.apply(lambda r: r.sg if r.ly_do_ghi == 'hidden' else [], axis=1)
P = V.groupby(['ma_hv', 'video']).agg(sg=('sg', 'sum'), sgh=('sg_hidden', 'sum')).reset_index()
P['d'] = P.video.map(dur)
P = P.dropna(subset=['d'])
P['cov'] = P.sg.map(ulen) / P.d
P['done'] = P['cov'] >= 0.9
P['played'] = P.sg.map(lambda s: sum(b - a for a, b in s))
P['played_hidden'] = P.sgh.map(lambda s: sum(b - a for a, b in s))
U['video_mo'] = P.groupby('ma_hv').size()
U['video_xem_het'] = P[P.done].groupby('ma_hv').size()
U['giay_phat'] = P.groupby('ma_hv').played.sum()
U['giay_phat_luc_an_tab'] = P.groupby('ma_hv').played_hidden.sum()

C = rd('05_tutor_chat.csv')
C = C[C.ma_hv.isin(keep)]
t = C.cau_hoc_vien_viet.fillna('').str.strip()
C['bam_nut'] = t.str.lower().str.startswith('giải thích giúp mình đoạn này') | (t == 'Vì sao mình chọn sai câu này?')
C['ngan'] = t.str.split().str.len().fillna(0) <= 2
U['tin_tu_viet'] = C[~C.bam_nut].groupby('ma_hv').size()
U['tin_tu_viet_ngan'] = C[~C.bam_nut & C.ngan].groupby('ma_hv').size()
U['tin_bam_nut'] = C[C.bam_nut].groupby('ma_hv').size()
U['tra_loi_ban_hoc_ai'] = C[C.kieu == 'reply'].groupby('ma_hv').size()
A = rd('06_ai_classmate_messages.csv', usecols=['ma_hv'])
U['duoc_ban_hoc_ai_hoi'] = A[A.ma_hv.isin(keep)].groupby('ma_hv').size()
N = rd('07_notebook_entries.csv')
U['y_trong_so'] = N[N.ma_hv.isin(keep)].groupby('ma_hv').size()
U = U.fillna(0)
for c in U.columns:
    if c not in ('giay_phat', 'giay_phat_luc_an_tab'):
        U[c] = U[c].astype(int)
U['nhom_lop'] = L.set_index('ma_hv').nhom_lop.reindex(U.index)

# ---- định nghĩa nhóm (chọn) ----
REG_DAYS, REG_WEEKS, SELF, REPLY, NB = 3, 2, 5, 3, 1


def seg(r, d=REG_DAYS, w=REG_WEEKS, s=SELF, rp=REPLY, nb=NB):
    regular = r.so_ngay >= d and r.so_tuan >= w
    active = r.tin_tu_viet >= s or r.tra_loi_ban_hoc_ai >= rp or r.y_trong_so >= nb
    if regular and active:
        return '3 Học chủ động'
    if regular:
        return '2 Học đều'
    return '1 Ghé qua'


U['nhom'] = U.apply(seg, axis=1)
N_ACT = len(U)

# 1. phân bố từng trục (để chọn ngưỡng)
def hist(col, bins, labels):
    c = pd.cut(U[col], bins=bins, labels=labels, right=False)
    h = c.value_counts().reindex(labels).fillna(0).astype(int).reset_index()
    h.columns = ['muc', 'so_nguoi']
    h['pct'] = (h.so_nguoi / N_ACT * 100).round(1)
    h['truc'] = col
    return h[['truc', 'muc', 'so_nguoi', 'pct']]


dist = pd.concat([
    hist('so_ngay', [1, 2, 3, 4, 6, 10, 1000], ['1', '2', '3', '4–5', '6–9', '10+']),
    hist('so_tuan', [1, 2, 3, 4, 100], ['1', '2', '3', '4+']),
    hist('tin_tu_viet', [0, 1, 3, 5, 10, 20, 10000], ['0', '1–2', '3–4', '5–9', '10–19', '20+']),
    hist('tra_loi_ban_hoc_ai', [0, 1, 3, 10, 10000], ['0', '1–2', '3–9', '10+']),
    hist('video_xem_het', [0, 1, 3, 6, 11, 10000], ['0', '1–2', '3–5', '6–10', '11+']),
    hist('y_trong_so', [0, 1, 3, 10000], ['0', '1–2', '3+']),
])
dist.to_csv(OUT + 'phan_bo_truc.csv', index=False)

# 2. vì sao số ngày >=3 và số tuần >=2: tỷ lệ xem hết theo số ngày
byday = U.assign(muc=pd.cut(U.so_ngay, [1, 2, 3, 4, 6, 10, 1000], labels=['1', '2', '3', '4–5', '6–9', '10+'], right=False)).groupby('muc', observed=False).agg(
    so_nguoi=('so_ngay', 'size'), video_xem_het_tb=('video_xem_het', 'mean'),
    pct_xem_het_1=('video_xem_het', lambda x: (x >= 1).mean() * 100)).round(1).reset_index()
byday.to_csv(OUT + 'theo_so_ngay.csv', index=False)

# 3. vì sao tin tự viết >=5: tin 1–4 phần lớn là tin ngắn / chào
bymsg = U[U.tin_tu_viet > 0].assign(muc=pd.cut(U.tin_tu_viet, [1, 3, 5, 10, 20, 10000], labels=['1–2', '3–4', '5–9', '10–19', '20+'], right=False)).groupby('muc', observed=False).agg(
    so_nguoi=('tin_tu_viet', 'size'), tin_tu_viet=('tin_tu_viet', 'sum'), tin_ngan=('tin_tu_viet_ngan', 'sum'),
    so_ngay_tv=('so_ngay', 'median'), video_xem_het_tb=('video_xem_het', 'mean')).reset_index()
bymsg['pct_tin_ngan'] = (bymsg.tin_ngan / bymsg.tin_tu_viet * 100).round(1)
bymsg['video_xem_het_tb'] = bymsg.video_xem_het_tb.round(1)
bymsg.to_csv(OUT + 'theo_tin_tu_viet.csv', index=False)

# 4. độ nhạy ngưỡng: đổi từng ngưỡng, nhóm thay đổi thế nào, kết luận còn đứng không
rows = []
for d in [2, 3, 4]:
    for w in [1, 2]:
        for s in [3, 5, 10]:
            g = U.apply(lambda r: seg(r, d, w, s), axis=1)
            pro, reg = U[g == '3 Học chủ động'], U[g == '2 Học đều']
            rows.append({'so_ngay_toi_thieu': d, 'so_tuan_toi_thieu': w, 'tin_tu_viet_toi_thieu': s,
                         'chon': d == REG_DAYS and w == REG_WEEKS and s == SELF,
                         'ghe_qua': int((g == '1 Ghé qua').sum()), 'hoc_deu': len(reg), 'hoc_chu_dong': len(pro),
                         'video_xem_het_tb_hoc_deu': round(reg.video_xem_het.mean(), 1),
                         'video_xem_het_tb_chu_dong': round(pro.video_xem_het.mean(), 1)})
sens = pd.DataFrame(rows)
sens.to_csv(OUT + 'do_nhay_nguong.csv', index=False)

# 5. so sánh nhóm (chỉ số dùng để chia và chỉ số KHÔNG dùng để chia)
U['ty_le_xem_het'] = np.where(U.video_mo > 0, U.video_xem_het / U.video_mo.replace(0, np.nan), np.nan)
cmp = U.groupby('nhom').agg(
    so_nguoi=('so_ngay', 'size'),
    so_ngay_tv=('so_ngay', 'median'),
    video_xem_het_tb=('video_xem_het', 'mean'),
    pct_xem_het_1=('video_xem_het', lambda x: (x >= 1).mean() * 100),
    ty_le_xem_het_video_da_mo=('ty_le_xem_het', lambda x: x.mean() * 100),
    tin_tu_viet_tb=('tin_tu_viet', 'mean'),
    tra_loi_ban_hoc_ai_tb=('tra_loi_ban_hoc_ai', 'mean'),
    tin_bam_nut_tb=('tin_bam_nut', 'mean'),
    pct_viet_so=('y_trong_so', lambda x: (x >= 1).mean() * 100)).round(1).reset_index()
cmp['pct_nguoi_hoat_dong'] = (cmp.so_nguoi / N_ACT * 100).round(1)
cmp.to_csv(OUT + 'so_sanh_nhom.csv', index=False)

# 6. kiểm pro user: nhóm lớp, bấm nút, video chạy lúc ẩn tab
pro = U[U.nhom == '3 Học chủ động']
chk = pd.DataFrame([
    {'kiem': 'Thuộc nhóm nội bộ / test (dev, labcoach-k3, không ghi)', 'so_nguoi': int(pro.nhom_lop.isin(['dev', 'labcoach-k3', '(không ghi)']).sum())},
    {'kiem': 'Thuộc AI20K Level 3-4', 'so_nguoi': int((pro.nhom_lop == 'AI20K Level 3-4').sum())},
    {'kiem': 'Thuộc lớp 3A / 3B', 'so_nguoi': int(pro.nhom_lop.isin(['3A', '3B']).sum())},
    {'kiem': 'Tin bấm nút nhiều hơn tin tự viết', 'so_nguoi': int((pro.tin_bam_nut > pro.tin_tu_viet).sum())},
    {'kiem': 'Vào nhóm chỉ nhờ tin tự viết, mà >50% tin tự viết là tin ≤2 chữ', 'so_nguoi': int(((pro.tra_loi_ban_hoc_ai < REPLY) & (pro.y_trong_so < NB) & (pro.tin_tu_viet_ngan > pro.tin_tu_viet / 2)).sum())},
    # Không kiểm được 'để video chạy ở tab khác': flush ly_do_ghi=hidden chỉ báo lúc chuyển tab, các đoạn trong đó phát khi tab còn mở.
])
chk['tong_pro'] = len(pro)
chk.to_csv(OUT + 'kiem_pro_user.csv', index=False)

# 7. pro vào nhóm nhờ điều kiện nào
why = pd.DataFrame([
    {'dieu_kien': 'Tin tự viết ≥5', 'so_nguoi': int((pro.tin_tu_viet >= SELF).sum())},
    {'dieu_kien': 'Trả lời bạn học AI ≥3', 'so_nguoi': int((pro.tra_loi_ban_hoc_ai >= REPLY).sum())},
    {'dieu_kien': 'Viết ≥1 ý trong sổ', 'so_nguoi': int((pro.y_trong_so >= NB).sum())},
    {'dieu_kien': 'Chỉ nhờ đúng 1 điều kiện', 'so_nguoi': int((((pro.tin_tu_viet >= SELF).astype(int) + (pro.tra_loi_ban_hoc_ai >= REPLY).astype(int) + (pro.y_trong_so >= NB).astype(int)) == 1).sum())},
])
why.to_csv(OUT + 'pro_vao_nhom_nho.csv', index=False)

# 8. điểm cho biểu đồ phân tán (không có mã người học)
U[['so_ngay', 'tin_tu_viet', 'video_xem_het', 'nhom']].to_csv(OUT + 'diem_nguoi_hoc.csv', index=False)

print('nguoi hoat dong', N_ACT)
for f in ['phan_bo_truc', 'theo_so_ngay', 'theo_tin_tu_viet', 'do_nhay_nguong', 'so_sanh_nhom', 'kiem_pro_user', 'pro_vao_nhom_nho']:
    print('==', f); print(pd.read_csv(OUT + f + '.csv').to_string(index=False))
