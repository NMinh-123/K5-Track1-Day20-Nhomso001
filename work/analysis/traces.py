"""CP 1.2 · Đối chiếu thao tác đã làm trên app với dấu vết trong data."""
from load import *
import pandas as pd, numpy as np
L,S,V,E,C,A,NE,NV = load_all()

print("02 su_kien:", S.su_kien.value_counts().to_dict())
print("02 man_hinh:", S.man_hinh.value_counts().to_dict())
print("04 su_kien:", E.su_kien.value_counts().to_dict())
print("04 ly_do_ghi:", E.ly_do_ghi.value_counts().to_dict())
print("04 tua_qua_cau_hoi=1:", int((E.tua_qua_cau_hoi==1).sum()))

# video_ended có thật sự xem tới cuối không: so phủ đoạn đã phát của cặp người×video
def cover(segs):
    iv=[]
    for s in segs.dropna():
        for p in str(s).split(';'):
            if '-' in p:
                a,b=p.split('-'); iv.append((float(a),float(b)))
    iv.sort(); tot=0; cur=None
    for a,b in iv:
        if cur is None or a>cur[1]: 
            if cur: tot+=cur[1]-cur[0]
            cur=[a,b]
        else: cur[1]=max(cur[1],b)
    if cur: tot+=cur[1]-cur[0]
    return tot
g = E[E.su_kien=='video_segments_flushed'].groupby(['ma_hv','video']).cac_doan_da_xem.apply(cover).rename('giay_xem').reset_index()
ended = E[E.su_kien=='video_ended'][['ma_hv','video']].drop_duplicates().merge(g,how='left').merge(V[['video','do_dai_giay']],how='left')
ended['pct']=(ended.giay_xem.fillna(0)/ended.do_dai_giay).clip(upper=1)
print("cặp có video_ended:",len(ended),"| phủ <50%:",int((ended.pct<0.5).sum()),"| <90%:",int((ended.pct<0.9).sum()))
seek_end = E[(E.su_kien=='video_seeked')].merge(V[['video','do_dai_giay']])
print("lượt tua tới >=95% độ dài:", int((seek_end.tua_den_giay>=0.95*seek_end.do_dai_giay).sum()))

print("05 kenh×kieu:"); print(pd.crosstab(C.kenh,C.kieu))
btn1 = C.cau_hoc_vien_viet.str.contains('giải thích giúp mình đoạn này trong bài giảng',case=False,na=False)
btn2 = C.cau_hoc_vien_viet.str.contains('Vì sao mình chọn sai câu này',case=False,na=False)
print("tin bấm nút: bôi đen slide",int(btn1.sum()),"| chọn sai",int(btn2.sum()),"| /",len(C))
print("06 agent:", A.agent.value_counts().to_dict())
print("06 Snoop rows thiếu loi_ai_ma:", int(((A.agent=='Trợ giảng Snoop')&A.loi_ai_ma.isna()).sum()))
r = C[C.kieu=='reply']; print("reply có mã lời AI:", int(r.dang_tra_loi_loi_ai_ma.notna().sum()),"/",len(r))
print("08 su_kien:", NV.su_kien.value_counts().to_dict())
print("07 che_do:", NE.che_do.value_counts().to_dict(), "| so_lan_nho_nhan_xet:", NE.so_lan_nho_nhan_xet.describe().round(1).to_dict())
op = NV[NV.su_kien=='so_hieu_bai_opened'].ma_hv.nunique(); wr = NE.ma_hv.nunique()
print("08 người mở sổ:",op,"| 07 người có ý đã viết:",wr)
