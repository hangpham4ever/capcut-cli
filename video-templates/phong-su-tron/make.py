#!/usr/bin/env python3
"""Dựng video "Phóng sự trộn" (E trailer · G chia đôi · H khung vàng · F album).
Cách dùng:  python3 make.py <WORK> <bước>   bước: tts | shots | preview [giây,giây..] | overlay | mix | all
WORK chứa config.json và thư mục ảnh/video gốc (config.src_dir). Mọi file trung gian nằm trong WORK/build."""
import json, os, re, subprocess, sys, wave, shutil
HERE = os.path.dirname(os.path.abspath(__file__))
SFX = os.environ.get('SFX_DIR', '/home/user/ghost-editor/library/sfx')
W = os.path.abspath(sys.argv[1]); STEP = sys.argv[2] if len(sys.argv) > 2 else 'all'
C = json.load(open(f'{W}/config.json')); SRC = f"{W}/{C.get('src_dir','src')}"; O = f'{W}/build'
os.makedirs(O, exist_ok=True); os.makedirs(f'{O}/vo', exist_ok=True)
L = C['lines']

def run(*a): subprocess.run(a, check=True)
def probe(f): return float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f]).decode())

def tts():
    """Giọng đọc VieNeu (cài sẵn). Bỏ qua câu đã có file; xoá build/vo/lNN.wav để đọc lại."""
    todo = [i for i in range(len(L)) if not os.path.exists(f'{O}/vo/l{i:02d}.wav')]
    if not todo: return
    py = f'{O}/_tts.py'
    open(py,'w').write("import json,sys\nfrom vieneu import Vieneu\nv=Vieneu();L=json.load(open(sys.argv[1]))['lines']\n"
        "for i in map(int,sys.argv[3].split(',')):\n a=v.infer(L[i],voice=sys.argv[2]);v.save(a,f'%s/vo/l{i:02d}.wav')\n" % O)
    run('vieneu-python', py, f'{W}/config.json', C.get('voice','Thục Đoan'), ','.join(map(str,todo)))

def timeline():
    dur=[]
    for i in range(len(L)):
        w=wave.open(f'{O}/vo/l{i:02d}.wav'); dur.append(w.getnframes()/w.getframerate())
    t=C.get('lead',1.2); starts=[]
    for d in dur: starts.append(t); t+=d+C.get('gap',0.45)
    total=t-C.get('gap',0.45)+C.get('tail',3.2)
    cues=[]
    for i,txt in enumerate(L):
        ch=[]
        for p in [p.strip() for p in re.split(r'(?<=[.,])\s+',txt) if p.strip()]:
            if ch and len(ch[-1])+len(p)<40: ch[-1]+=' '+p
            else: ch.append(p)
        tot=sum(map(len,ch)); t0=starts[i]
        for c in ch: d=dur[i]*len(c)/tot; cues.append([round(t0,3),round(t0+d,3),c]); t0+=d
    T={'starts':starts,'dur':dur,'total':total,'cues':cues,'cfg':C['overlay']}
    json.dump(T,open(f'{O}/timeline.json','w'),ensure_ascii=False,indent=1); return T

def vid_vf(src,ss,w,h=1920):
    d=probe(src)-ss; sp=max(0.6,min(1.0,d/w))   # quá ngắn thì quay chậm tối đa 0.6x rồi giữ khung cuối
    return f"scale=1080:{h}:force_original_aspect_ratio=increase,crop=1080:{h},setpts=PTS/{sp:.4f},fps=30,tpad=stop_mode=clone:stop_duration=8,setsar=1"

def shots():
    T=timeline(); S=T['starts']; bounds=[0]+S[1:]+[T['total']]
    lst=open(f'{O}/shots.txt','w'); k=0
    for i,p in enumerate(C['shots']):
        w=(bounds[i+1]-bounds[i])/len(p)
        for f,ss in p:
            out=f'{O}/s{k:02d}.mp4'; k+=1
            enc=['-t',f'{w:.3f}','-r','30','-c:v','libx264','-crf','17','-preset','fast','-pix_fmt','yuv420p',out]
            if isinstance(f,list):            # ["split", trên, giây, dưới, giây]
                _,a,sa,b,sb=f
                fc=f"[0:v]{vid_vf(f'{SRC}/{a}',sa,w,960)}[t];[1:v]{vid_vf(f'{SRC}/{b}',sb,w,960)}[u];[t][u]vstack[v]"
                cmd=['ffmpeg','-v','error','-y','-ss',str(sa),'-i',f'{SRC}/{a}','-ss',str(sb),'-i',f'{SRC}/{b}','-filter_complex',fc,'-map','[v]',*enc]
            elif f.lower().endswith(('.jpg','.jpeg','.png','.heic')):
                from PIL import Image; im=Image.open(f'{SRC}/{f}'); ar=im.width/im.height; n=int(w*30)+2
                if ar>1.5:   # ảnh ngang: nền mờ + ảnh giữa zoom chậm
                    vf=(f"[0:v]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,boxblur=30:3[bg];"
                        f"[0:v]scale=1080:-2,zoompan=z='1+0.06*on/{n}':x='iw/2-iw/zoom/2':y='ih/2-ih/zoom/2':d={n}:s=1080x608:fps=30[fg];"
                        f"[bg]loop={n}:1:0,fps=30[bg2];[bg2][fg]overlay=0:(H-h)/2-80:shortest=1,setsar=1[v]")
                else:
                    vf=f"[0:v]scale=-2:2100,crop=1080:1920,zoompan=z='1+0.08*on/{n}':x='iw/2-iw/zoom/2':y='ih/2-ih/zoom/2':d={n}:s=1080x1920:fps=30,setsar=1[v]"
                cmd=['ffmpeg','-v','error','-y','-i',f'{SRC}/{f}','-filter_complex',vf,'-map','[v]',*enc]
            else:
                cmd=['ffmpeg','-v','error','-y','-ss',str(ss),'-i',f'{SRC}/{f}','-an','-vf',vid_vf(f'{SRC}/{f}',ss,w),*enc]
            run(*cmd); lst.write(f"file '{out}'\n")
    lst.close()
    run('ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',f'{O}/shots.txt','-c','copy',f'{O}/base.mp4')

def overlay_run(preview=None):
    timeline(); shutil.copy(f'{HERE}/overlay.html',f'{O}/ov.html')
    for ph in C['overlay'].get('album',{}).get('photos',[]): shutil.copy(f"{SRC}/{ph['src']}",f"{O}/{ph['src']}")
    env=dict(os.environ,NODE_PATH=subprocess.check_output(['npm','root','-g']).decode().strip())
    subprocess.run(['node',f'{HERE}/render.cjs',O]+([preview] if preview else []),check=True,env=env)
    if preview:   # ghép lên khung video để xem
        from PIL import Image
        ts=preview.split(','); sheet=Image.new('RGB',(270*min(6,len(ts)),480*((len(ts)+5)//6)))
        for i,t in enumerate(ts):
            run('ffmpeg','-v','error','-y','-ss',t,'-i',f'{O}/base.mp4','-frames:v','1',f'{O}/bg_{t}.png')
            bg=Image.open(f'{O}/bg_{t}.png').convert('RGBA'); bg.alpha_composite(Image.open(f'{O}/pv_{t}.png').convert('RGBA'))
            sheet.paste(bg.convert('RGB').resize((270,480)),((i%6)*270,(i//6)*480))
        sheet.save(f'{O}/preview.jpg',quality=85); print('->',f'{O}/preview.jpg')

def mix():
    T=json.load(open(f'{O}/timeline.json')); S,D,tot=T['starts'],T['dur'],T['total']; ov=C['overlay']
    ins=[];f=[];k=0
    for i,s in enumerate(S):
        ins+=['-i',f'{O}/vo/l{i:02d}.wav'];f.append(f'[{k}:a]aformat=sample_rates=48000:channel_layouts=stereo,adelay={int(s*1000)}:all=1[x{k}]');k+=1
    vo=k; sfx=[]
    if 'counter' in ov:
        c=ov['counter']; ln=c['line']; st=c['steps']
        sfx+=[('cc0-riser-short.wav',S[ln]+D[ln]*st[0][0]-0.2,0.18),('cc0-deep-boom.wav',S[ln]+D[ln]*st[-1][1],0.5)]
    if 'split' in ov: sfx.append(('cc0-whoosh-reverse.wav',S[ov['split']['from_line']]-0.4,0.35))
    if 'album' in ov:
        f0=S[ov['album']['line']]-0.25
        sfx+=[('cc0-paper-flip.wav',f0+0.3+0.85*j,0.5) for j in range(len(ov['album']['photos']))]
    if 'name_card' in ov: sfx.append(('cc0-gong-hit.wav',S[ov['name_card']['line']]+0.3,0.22))
    sfx.append(('cc0-swell-short.wav',S[-1]+D[-1]-0.6,0.3))
    for n,t,v in sfx:
        ins+=['-i',f'{SFX}/{n}'];f.append(f'[{k}:a]aformat=sample_rates=48000:channel_layouts=stereo,volume={v},adelay={int(t*1000)}:all=1[x{k}]');k+=1
    fc=';'.join(f)+';'+''.join(f'[x{i}]' for i in range(vo))+f'amix=inputs={vo}:normalize=0,apad,atrim=0:{tot:.3f},loudnorm=I=-16:TP=-1.5[v];'
    fc+=''.join(f'[x{i}]' for i in range(vo,k))+f'amix=inputs={k-vo}:normalize=0,apad,atrim=0:{tot:.3f}[s]'
    run('ffmpeg','-v','error','-y',*ins,'-filter_complex',fc,'-map','[v]','-ar','48000',f'{O}/voice.wav','-map','[s]','-ar','48000',f'{O}/sfx.wav')
    mus=f'{O}/music.mp3'
    if not os.path.exists(mus): run('curl','-sL','-o',mus,C['music'])
    out=f"{W}/{C.get('output','video')}.mp4"; mv=C.get('music_volume',0.17)
    fc=(f"[0:v]fps=30[b];[1:v]fps=30,format=rgba[o];[b][o]overlay=0:0:format=auto,format=yuv420p[v];[2:a]asplit[va][vk];"
        f"[3:a]atrim=0:{tot:.3f},volume={mv},afade=t=in:d=1.5,afade=t=out:st={tot-3.5:.3f}:d=3.5[m];"
        f"[m][vk]sidechaincompress=threshold=0.05:ratio=4:attack=50:release=400[md];[va][md][4:a]amix=inputs=3:normalize=0,alimiter=limit=0.95[a]")
    run('ffmpeg','-v','error','-y','-i',f'{O}/base.mp4','-i',f'{O}/ov.mov','-i',f'{O}/voice.wav','-i',mus,'-i',f'{O}/sfx.wav',
        '-filter_complex',fc,'-map','[v]','-map','[a]','-t',f'{tot:.3f}','-c:v','libx264','-crf','19','-preset','medium',
        '-c:a','aac','-b:a','192k','-movflags','+faststart',out)
    fm=lambda t:'%02d:%02d:%02d,%03d'%(t//3600,t%3600//60,int(t%60),int(round(t%1*1000))%1000)
    open(out[:-4]+'.srt','w').write(''.join(f"{i+1}\n{fm(a)} --> {fm(b)}\n{s}\n\n" for i,(a,b,s) in enumerate(T['cues'])))
    print('->',out)

if STEP in('tts','all'): tts()
if STEP in('shots','all'): shots()
if STEP=='preview': overlay_run(sys.argv[3] if len(sys.argv)>3 else '2,20,25,35,48,60,75')
if STEP in('overlay','all'): overlay_run()
if STEP in('mix','all'): mix()
