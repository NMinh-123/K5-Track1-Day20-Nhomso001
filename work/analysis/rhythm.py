"""CP 1.4 · Quan sát nhịp: người học vào app ngày nào, giờ nào; nội dung ngày học N được xem khi nào."""
from load import *
L,S,V,E,C,A,NE,NV = load_all()
import pandas as pd
pd.set_option('display.width',220); pd.set_option('display.max_rows',200)

# 1) phiên theo thứ trong tuần, giờ
ss = S[S.su_kien=='session_started'].copy()
ss['dow']=ss.thoi_diem_vn.dt.day_name(); ss['h']=ss.thoi_diem_vn.dt.hour; ss['d']=ss.thoi_diem_vn.dt.date
print("session_started:",len(ss),"người:",ss.ma_hv.nunique())
print(ss.groupby('dow').ma_hv.agg(['size','nunique']).reindex(['Monday','Tuesday','Wednesday','Thursday','Friday','Saturday','Sunday']))
print("giờ:",ss.h.value_counts().sort_index().to_dict())
# 2) người dùng hoạt động theo ngày (mọi nguồn có thời gian)
ev = pd.concat([d[['ma_hv','thoi_diem_vn']] for d in (S,E,C,A,NV)])
ev['d']=ev.thoi_diem_vn.dt.date
daily=ev.groupby('d').ma_hv.nunique()
print("top 15 ngày đông nhất:"); print(daily.sort_values(ascending=False).head(15))
print("người/ngày theo tuần:"); print(ev.assign(w=ev.thoi_diem_vn.dt.to_period('W')).groupby('w').ma_hv.nunique())
# 3) ngày học N được xem vào ngày lịch nào (video events)
vo = E[E.su_kien=='video_opened'].copy(); vo['d']=vo.thoi_diem_vn.dt.date
t = vo.groupby('ngay_hoc').agg(nguoi=('ma_hv','nunique'),dau=('d','min'),
     trung_vi=('thoi_diem_vn',lambda s:s.median().date()),
     ngay_dinh=('d',lambda s:s.value_counts().idxmax()),
     share_dinh=('d',lambda s:round(s.value_counts().iloc[0]/len(s),2)))
print(t)
# 4) mỗi người: số ngày hoạt động / tuần hoạt động, khoảng cách giữa các ngày
pdays = ev.drop_duplicates(['ma_hv','d']).sort_values(['ma_hv','d'])
pdays['gap']=pdays.groupby('ma_hv').d.diff().dt.days if hasattr(pdays.d,'dt') else pd.to_datetime(pdays.d).groupby(pdays.ma_hv).diff().dt.days
pdays['gap']=pd.to_datetime(pdays.d).groupby(pdays.ma_hv).diff().dt.days
print("khoảng cách giữa 2 ngày hoạt động liên tiếp:",pdays.gap.describe().round(1).to_dict())
print(pdays.gap.value_counts().sort_index().head(15).to_dict())
