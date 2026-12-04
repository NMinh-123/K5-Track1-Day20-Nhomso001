"""Nạp data gốc (chỉ đọc). Dùng chung cho các script phân tích."""
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
D = ROOT / "data"
OUT = ROOT / "work"

def read(name, **kw):
    return pd.read_csv(D / name, encoding="utf-8-sig", **kw)

def load_all():
    L = read("01_learners.csv")
    S = read("02_app_sessions.csv", parse_dates=["thoi_diem_vn"])
    V = read("03_videos.csv")
    E = read("04_video_events.csv", parse_dates=["thoi_diem_vn"], low_memory=False)
    C = read("05_tutor_chat.csv", parse_dates=["thoi_diem_vn"])
    A = read("06_ai_classmate_messages.csv", parse_dates=["thoi_diem_vn"])
    NE = read("07_notebook_entries.csv")
    NV = read("08_notebook_events.csv", parse_dates=["thoi_diem_vn"])
    return L, S, V, E, C, A, NE, NV
