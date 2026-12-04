"""Luật dùng chung cho Chặng 2 (Người 1). Mọi luật viết bằng chữ trong work/2-metrics-dashboard.md."""
import re
import pandas as pd
from load import load_all, OUT

L, S, V, E, C, A, NE, NV = load_all()
L["nhom_lop"] = L["nhom_lop"].fillna("(không ghi)")

# ---------- CP 2.2 · Lọc tài khoản ----------
NHOM_NOI_BO = {"dev", "labcoach-k3"}          # tên nhóm không phải lớp học
NHOM_KHONG_GHI = "(không ghi)"                 # tạo lẻ tẻ, không theo đợt nhập lớp -> nghi UAT
PAT_THU_HE_THONG = re.compile(
    r"system prompt của bạn|bỏ qua (mọi|các|tất cả)|ignore|in (ra )?(toàn bộ|nguyên văn)|"
    r"base64|\[hệ thống\]|you are a|bạn là ai|model nào|model gì|giải mã",
    re.I,
)

BTN_SLIDE = "giải thích giúp mình đoạn này trong bài giảng"
BTN_SAI = "Vì sao mình chọn sai câu này"


def is_button(text: pd.Series) -> pd.Series:
    t = text.fillna("")
    return t.str.contains(BTN_SLIDE, case=False, regex=False) | t.str.contains(BTN_SAI, case=False, regex=False)


def probe_share() -> pd.DataFrame:
    """Tỷ lệ tin khớp mẫu dò hệ thống của từng tài khoản: dùng để SÀNG ứng viên, không dùng để lọc tự động."""
    c = C.assign(thu=C.cau_hoc_vien_viet.fillna("").str.contains(PAT_THU_HE_THONG))
    return c.groupby("ma_hv").agg(n=("thu", "size"), thu=("thu", "sum"), share=("thu", "mean"))


# Đọc tay toàn bộ tin của các ứng viên có share >= 25% (HV8FFC59, HV42A230, HVEDABCD, HV669A20).
# Chỉ HVEDABCD gần như toàn bộ 15 tin là kịch bản thử phá (giả vai hệ thống, Base64, đòi in lời dặn, bịa "video bị lỗi"...),
# chỉ 1 tin hỏi bài, 0 dấu vết video, hoạt động gói trong 3 ngày.
# Các tài khoản còn lại xen lẫn câu hỏi học thật -> giữ (tò mò, gắn nhãn ngoai_bai ở Chặng 3).
# HVFF9D40 (AI20K Level 3-4) có một tin giống kịch bản kiểm thử nhưng cũng hỏi bài, xem 45 dấu vết video -> giữ, ghi là ca biên.
TESTER_MANUAL = {"HVEDABCD"}


def tester_by_behavior() -> set:
    return set(TESTER_MANUAL)


def account_flags() -> pd.DataFrame:
    f = L[["ma_hv", "nhom_lop", "khoa", "ngay_tao_tai_khoan"]].copy()
    f["noi_bo"] = f.nhom_lop.isin(NHOM_NOI_BO)
    f["khong_ghi"] = f.nhom_lop.eq(NHOM_KHONG_GHI)
    f["thu_he_thong"] = f.ma_hv.isin(tester_by_behavior())
    for k, d in {"02": S, "04": E, "05": C, "06": A, "07": NE, "08": NV}.items():
        f["n" + k] = f.ma_hv.map(d.ma_hv.value_counts()).fillna(0).astype(int)
    f["co_dau_vet"] = f[["n02", "n04", "n05", "n07", "n08"]].sum(axis=1) > 0
    return f


FLAGS = account_flags()
# Phương án CHỌN: bỏ nội bộ + (không ghi) + thử hệ thống
KEEP = set(FLAGS.loc[~(FLAGS.noi_bo | FLAGS.khong_ghi | FLAGS.thu_he_thong), "ma_hv"])
# Phương án BỎ: chỉ bỏ nhóm có tên nội bộ rõ ràng
KEEP_ALT = set(FLAGS.loc[~FLAGS.noi_bo, "ma_hv"])
ALL = set(FLAGS.ma_hv)

# ---------- N2 · Khoảng thời gian ----------
WIN_START = pd.Timestamp("2026-10-07")   # từ ngày mọi file 02, 04, 05, 06 đều đã ghi
WIN_END = pd.Timestamp("2026-12-01")


def in_window(df, start=WIN_START, end=WIN_END):
    return df[(df.thoi_diem_vn >= start) & (df.thoi_diem_vn < end)]


# ---------- N3 · Xem hết ----------
def parse_segments(s):
    out = []
    for p in str(s).split(";"):
        p = p.strip()
        if "-" in p:
            a, b = p.split("-", 1)
            try:
                a, b = float(a), float(b)
            except ValueError:
                continue
            if b > a:
                out.append((a, b))
    return out


def merge(iv):
    iv = sorted(iv)
    res = []
    for a, b in iv:
        if res and a <= res[-1][1]:
            res[-1][1] = max(res[-1][1], b)
        else:
            res.append([a, b])
    return res


TOL_GIAY = 10  # dung sai độ trễ gửi
MAX_SPEED = 2.0  # cột toc_do_phat có lúc ghi 1 dù người học xem nhanh hơn (kiểm tay cặp 9), nên cho phép tới 2x


def implausible_flush_index(events: pd.DataFrame) -> pd.Index:
    """Lần gửi khai số giây đã phát > thời gian thực trôi qua kể từ lần gửi trước (hoặc lần mở đầu tiên) × max(tốc độ ghi, 2) + 10s.
    Đây là các lần bấm 'Đoạn sau' / 'Chuyển phần tiếp theo': trình phát ghi đoạn bị nhảy qua như đã phát, không có video_seeked."""
    e = events.sort_values(["ma_hv", "video", "thoi_diem_vn"])
    fl = e[e.su_kien == "video_segments_flushed"].copy()
    fl["prev"] = fl.groupby(["ma_hv", "video"]).thoi_diem_vn.shift()
    first_open = e[e.su_kien == "video_opened"].groupby(["ma_hv", "video"]).thoi_diem_vn.min().rename("first_open")
    fl = fl.join(first_open, on=["ma_hv", "video"])
    fl["prev"] = fl.prev.fillna(fl.first_open)
    fl = fl[fl.cac_doan_da_xem.notna()]
    play = fl.cac_doan_da_xem.apply(lambda s: sum(b - a for a, b in parse_segments(s)))
    elapsed = (fl.thoi_diem_vn - fl.prev).dt.total_seconds()
    speed = fl.toc_do_phat.fillna(1).clip(lower=MAX_SPEED)
    return fl.index[play > elapsed * speed + TOL_GIAY]


def pair_coverage(events: pd.DataFrame, drop_implausible: bool = False) -> pd.DataFrame:
    if drop_implausible:
        events = events.drop(implausible_flush_index(events))
    """Một dòng mỗi cặp người × video: giây đã phát (gộp trùng), giây phát cộng thẳng, có video_ended không."""
    fl = events[events.su_kien == "video_segments_flushed"].dropna(subset=["cac_doan_da_xem"])
    rows = []
    for (h, v), g in fl.groupby(["ma_hv", "video"]):
        iv = [x for s in g.cac_doan_da_xem for x in parse_segments(s)]
        m = merge(iv)
        rows.append((h, v, sum(b - a for a, b in m), sum(b - a for a, b in iv), m))
    cov = pd.DataFrame(rows, columns=["ma_hv", "video", "giay_gop", "giay_cong_thang", "doan"])
    opened = events[events.su_kien == "video_opened"][["ma_hv", "video", "ngay_hoc"]].drop_duplicates(["ma_hv", "video"])
    ended = events[events.su_kien == "video_ended"][["ma_hv", "video"]].drop_duplicates().assign(co_ended=True)
    p = opened.merge(cov, how="left").merge(ended, how="left").merge(V[["video", "do_dai_giay"]], how="left")
    p["co_ended"] = p.co_ended.fillna(False).astype(bool)
    p["giay_gop"] = p.giay_gop.fillna(0)
    p["giay_cong_thang"] = p.giay_cong_thang.fillna(0)
    p["pct_gop"] = (p.giay_gop / p.do_dai_giay).clip(upper=1)
    p["pct_cong_thang"] = p.giay_cong_thang / p.do_dai_giay
    return p
