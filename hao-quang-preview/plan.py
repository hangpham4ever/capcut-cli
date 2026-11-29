import json,subprocess,re
S=json.load(open('script.json'))
def dur(f):return float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f]))
def chunks(t,mx=62):
    import math
    n=math.ceil(len(t)/mx);words=t.split()
    if n<=1: return [t]
    tgt=len(t)/n;out=[];cur=''
    for w in words:
        cand=(cur+' '+w).strip()
        if cur and len(out)<n-1 and (len(cand)>tgt*1.15 or (len(cur)>=tgt*0.7 and cur.endswith((',','.',':','?')))):
            out.append(cur);cur=w
        else: cur=cand
    out.append(cur);return out
segs=[];t=0.6;audio=[]
for i,(s,a,txt,disp) in enumerate(S):
    d=dur(f'aud/a{i:02d}.wav');disp=disp or txt
    nxt=S[i+1][0] if i+1<len(S) else None
    gap=1.8 if nxt is None else (0.8 if nxt!=s else 0.45)
    audio.append((t,f'aud/a{i:02d}.wav'))
    cs=chunks(disp);tot=sum(len(c) for c in cs);st=t
    for k,c in enumerate(cs):
        e=st+d*len(c)/tot if k<len(cs)-1 else t+d+gap
        segs.append([round(st,3),round(e,3),s,a,c]);st=e
    t+=d+gap
segs[0][0]=0
json.dump({'segs':segs,'audio':audio,'total':t},open('plan.json','w'),ensure_ascii=False,indent=0)
print(len(segs),round(t,1))
