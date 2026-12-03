"""Deterministic layered cel-talk renderer. Requires Pillow, numpy and FFmpeg."""
import argparse, json, math, subprocess, os, shutil, hashlib
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

def run(project, output, font_override=None, check=False):
    p=Path(project).resolve(); cfg=json.loads((p/'rig.json').read_text(encoding='utf-8'))
    out=Path(output).resolve()
    W,H=1280,720; fps=30
    for tool in ['ffmpeg','ffprobe']:
        if not shutil.which(tool): raise SystemExit(f'{tool} must be installed and on PATH')
    requested=font_override or os.environ.get('CEL_TALK_FONT') or cfg.get('font')
    candidates=[requested] if requested else ['C:/Windows/Fonts/YuGothB.ttc','/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc','/System/Library/Fonts/ヒラギノ角ゴシック W6.ttc']
    fontpath=next((f for f in candidates if f and Path(f).is_file()),None)
    if not fontpath: raise SystemExit('Japanese font missing. Pass --font /path/to/Japanese-font.ttf or set CEL_TALK_FONT.')
    if (p/'manifest.json').exists():
        for name,digest in json.loads((p/'manifest.json').read_text(encoding='utf-8')).items():
            asset=p/name
            if not asset.is_file() or hashlib.sha256(asset.read_bytes()).hexdigest()!=digest:
                raise SystemExit(f'Demo integrity check failed: {name}. For a deliberately edited project, remove its copied manifest.json.')
    ImageFont.truetype(fontpath,27)
    def font(n): return ImageFont.truetype(fontpath,n)
    raw=subprocess.check_output(['ffmpeg','-v','error','-i',str(p/cfg['audio']),'-f','f32le','-ar','24000','-ac','1','-'])
    audio=np.frombuffer(raw,dtype='<f4'); duration=len(audio)/24000
    rms=np.array([np.sqrt(np.mean(audio[i:i+800]**2)) for i in range(0,len(audio),800)])
    if not len(audio): raise SystemExit('Audio is empty')
    scale=max(float(np.percentile(rms,90)),.01)
    levels=np.minimum(rms/scale,1)
    events=json.loads((p/cfg['timeline']).read_text(encoding='utf-8'))
    previous_end=0.0
    for event in events:
        if not (0<=event['start']<event['end']<=duration+.05 and event['start']>=previous_end-1e-6 and type(event['state']) is int and 0<=event['state']<=5):
            raise SystemExit(f'Invalid or overlapping viseme event: {event}')
        previous_end=event['end']
    for key in ['character','mouth_atlas']:
        with Image.open(p/cfg[key]) as asset: asset.verify()
    for name in ['half','closed']:
        with Image.open(p/cfg['eye_plates'][name]) as asset: asset.verify()
    if check:
        print(json.dumps({'status':'ok','duration':duration,'events':len(events),'font':fontpath,'api_calls':0},ensure_ascii=False)); return
    if out.exists() and any(out.iterdir()): raise SystemExit('Output folder is not empty; choose a new --output folder.')
    out.mkdir(parents=True,exist_ok=True)
    (out/'visemes.json').write_text(json.dumps(events,ensure_ascii=False,indent=2),encoding='utf-8')
    states=[]
    for i in range(len(levels)):
        t=i/fps+.025
        event=next((e for e in events if e['start']<=t<e['end']),None)
        states.append(0 if rms[i]<.008 else event['state'] if event else 0)
    img=Image.open(p/cfg['character']).convert('RGBA')
    size=tuple(cfg['character_size']); base=img.resize(size,Image.Resampling.LANCZOS)
    sw,sh=size; mx,my=[int(v*s) for v,s in zip(cfg['mouth'],size)]
    atlas=Image.open(p/cfg['mouth_atlas']).convert('RGBA')
    # Atlas cell crop bounds and anchors are calibrated to this generated sheet.
    boxes=cfg['mouth_boxes']
    widths=cfg['mouth_widths']; anchors=cfg['mouth_anchors']
    mouths=[]
    for k,(box,width,anchor) in enumerate(zip(boxes,widths,anchors)):
        tile=atlas.crop(box); tile=tile.resize((width,round(tile.height*width/tile.width)),Image.Resampling.LANCZOS)
        layer=Image.new('RGBA',size); layer.alpha_composite(tile,(mx-width//2,my-round(tile.height*anchor)))
        layer.save(out/f'mouth-{k}.png'); mouths.append(layer)
    eye_plates=[base]
    for name in ['half','closed']:
        edited=Image.open(p/cfg['eye_plates'][name]).convert('RGBA').resize(size,Image.Resampling.LANCZOS)
        mask=Image.new('L',size); md=ImageDraw.Draw(mask)
        # Copy only the eye regions; the original face, nose and hair remain fixed.
        for ex,ey in cfg['eyes']:
            x,y=int(ex*sw),int(ey*sh)
            md.ellipse((x-41,y-22,x+41,y+26),fill=255)
        mask=mask.filter(ImageFilter.GaussianBlur(4))
        plate=Image.composite(edited,base,mask); eye_plates.append(plate)
        plate.save(out/f'eyes-{name}.png')
    poses={}
    for st in range(6):
        for eye in range(3):
            pose=eye_plates[eye].copy(); pose.alpha_composite(mouths[st]); poses[st,eye]=pose
            pose.save(out/f'pose-{st}-{eye}.png')
    bg=Image.new('RGB',(W,H),'#161e25'); d=ImageDraw.Draw(bg)
    d.rounded_rectangle((400,84,1248,610),radius=22,fill='#cba16c')
    # Shoji background, deliberately independent from the character.
    for x in range(420,1240,100):
        for y in range(102,590,82):
            d.rectangle((x,y,x+88,y+70),fill=('#f0d6a0' if (x+y)%3 else '#ead09b'))
    d.rectangle((400,578,1248,610),fill='#694e3b')
    bg.save(out/'background.png')
    subs=cfg['subtitles']; blink_times=cfg.get('blink_times',[2.9,6.1,10.7,14.1,18.9,23.0,26.2])
    def frame(i):
        t=i/fps; state=states[min(i,len(states)-1)]; im=bg.convert('RGBA')
        phase=next((t-b for b in blink_times if 0<=t-b<.24),None)
        eye=0 if phase is None else (1 if phase<.045 or phase>.12 else 2)
        # Accent nods are localized to speech beats rather than perpetual sway.
        nod=sum(math.exp(-((t-c)/.19)**2) for c in cfg['nod_times'])
        angle=.22*math.sin(t*.65)+.55*nod
        pose=poses[state,eye]
        if i>0 and states[i-1]!=state and rms[i]>=.008:
            pose=Image.blend(poses[states[i-1],eye],pose,.75)
        pose=pose.rotate(angle,resample=Image.Resampling.BICUBIC)
        x,y=cfg['position']; im.alpha_composite(pose,(x,y+round(2*nod)))
        d=ImageDraw.Draw(im)
        # Mask stage overflow; all titles and subtitles remain separate layers.
        d.rectangle((0,0,W,83),fill='#161e25'); d.rectangle((0,610,W,H),fill='#161e25')
        d.rectangle((1249,84,1279,610),fill='#161e25')
        d.text((32,20),'CEL TALK / 一枚の絵が、話しだす。',font=font(29),fill='#f5ebd7')
        d.rounded_rectangle((1026,24,1246,57),radius=16,fill='#334337')
        d.text((1044,29),'動画生成AI 不使用',font=font(17),fill='#d4e5bb')
        d.text((32,105),'発音に合わせる、6つの口',font=font(23),fill='#f3e9d7')
        labels=['閉','あ','い','う','え','お']
        for st in range(6):
            left=32+(st%3)*116; top=155+(st//3)*49
            d.rounded_rectangle((left,top,left+103,top+41),radius=9,fill='#edb67b' if st==state else '#293943')
            d.text((left+40,top+5),labels[st],font=font(22),fill='#242a2c' if st==state else '#c2ccd0')
        d.text((32,273),'VOICE LEVEL',font=font(16),fill='#9daab1')
        for n in range(32):
            v=levels[max(0,min(i-31+n,len(levels)-1))]
            bx=32+n*10; bh=max(3,int(v*115))
            d.rounded_rectangle((bx,426-bh,bx+6,426),radius=2,fill='#edaa6b' if n>26 else '#688f8f')
        d.text((32,450),'01  描き下ろしの口・まぶた',font=font(19),fill='#c4d1d4')
        d.text((32,485),'02  開 → 半閉じ → 閉じる',font=font(19),fill='#c4d1d4')
        d.text((32,536),'03  言葉の区切りで、うなずく',font=font(18),fill='#ebbc85')
        d.text((32,576),'PROTOTYPE 02 / VOWEL-GUIDED CELS',font=font(12),fill='#87969d')
        caption=next((s['text'] for s in subs if s['start']<=t<s['end']),'')
        if caption:
            lines=caption.split('\n')
            for j,line in enumerate(lines):
                box=d.textbbox((0,0),line,font=font(27)); width=box[2]
                d.text(((W-width)/2,628+j*36),line,font=font(27),fill='#fff6e6')
        d.rectangle((0,715,int(W*t/duration),719),fill='#e8ac70')
        return im.convert('RGB')
    cmd=['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(fps),'-i','-','-i',str(p/cfg['audio']),'-c:v','libx264','-preset','fast','-crf','19','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',str(out/'prototype.mp4')]
    proc=subprocess.Popen(cmd,stdin=subprocess.PIPE)
    count=math.ceil(duration*fps)
    for i in range(count):
        im=frame(i); proc.stdin.write(im.tobytes())
        if i==60: im.save(out/'preview.jpg',quality=95)
        if i in [88,89,90,91,92,93,94,95,100,247,360,500]: im.save(out/f'check-{i}.jpg',quality=95)
    proc.stdin.close()
    if proc.wait()!=0: raise RuntimeError('FFmpeg encoding failed')
    def stamp(t):
        ms=round(t*1000); return f'{ms//3600000:02}:{ms//60000%60:02}:{ms//1000%60:02},{ms%1000:03}'
    (out/'subtitles.srt').write_text('\n\n'.join(f"{i+1}\n{stamp(s['start'])} --> {stamp(s['end'])}\n{s['text']}" for i,s in enumerate(subs)),encoding='utf-8')
    report={'duration':duration,'frames':count,'fps':fps,'mouth_state_frames':{str(s):states.count(s) for s in range(6)},'silent_frames_with_open_mouth':sum(1 for r,s in zip(rms,states) if r<.008 and s!=0),'subtitle_timing':'manually placed using measured silence boundaries; not phoneme alignment','mouth_sync':'Scribe character timestamps + reviewed Japanese readings -> 6 visemes. Within-character phoneme timing is estimated, not acoustic phoneme alignment.','generated_video_model':False}
    (out/'validation.json').write_text(json.dumps(report,indent=2),encoding='utf-8')
    print(json.dumps(report,indent=2))

if __name__=='__main__':
    parser=argparse.ArgumentParser(description='Replay the Cel Talk demo offline; no API keys required.')
    parser.add_argument('--project',type=Path,help='Custom folder containing rig.json; defaults to bundled demo')
    parser.add_argument('--output',type=Path,default=Path.cwd()/'cel-talk-output',help='New or empty output directory')
    parser.add_argument('--font',help='Path to Japanese-capable TTF/OTF/TTC; font not redistributed')
    parser.add_argument('--check',action='store_true',help='Verify dependencies, assets and timings without rendering')
    args=parser.parse_args()
    run(args.project or Path(__file__).resolve().parents[1]/'assets/demo',args.output,args.font,args.check)
