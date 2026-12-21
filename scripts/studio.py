"""Python 3.9+, FFmpeg and ffprobe. Local preparation, no API."""
import argparse, hashlib, json, pathlib, subprocess, tempfile, re, shutil, time
from concurrent.futures import ThreadPoolExecutor
P=pathlib.Path
a=argparse.ArgumentParser()
a.add_argument('source',type=P)
a.add_argument('--cache',type=P,default=P.home()/'Movies'/'Nasluhu-cache')
a.add_argument('--speech',action='store_true')
a.add_argument('--model',default='small')
a.add_argument('--copy',type=P,help='Exact unchanged copy, no effects')
args=a.parse_args()
def run(*cmd):
 return subprocess.run(cmd,check=True,capture_output=True,text=True).stdout
def digest(p):
 h=hashlib.sha256()
 with p.open('rb') as f:
  for b in iter(lambda:f.read(4194304),b''):h.update(b)
 return h.hexdigest()
def save(p,data):
 p.write_text(json.dumps(data,ensure_ascii=False,indent=1))
def prepare(src):
 t=time.monotonic()
 src=src.resolve()
 key=digest(src)
 d=args.cache.resolve()/'v2'/key
 d.mkdir(parents=True,exist_ok=True)
 def build(name,fn):
  target=d/name
  if target.exists():return
  with tempfile.TemporaryDirectory(dir=d) as tmp:
   p=P(tmp)/name
   fn(p)
   if not p.stat().st_size:raise ValueError(name)
   p.replace(target)
 hit=(d/'preview.mp4').exists()
 build('info.json',lambda p:p.write_text(run('ffprobe','-v','error','-show_streams','-show_format','-of','json',src)))
 meta=json.loads((d/'info.json').read_text())
 audio=any(s['codec_type']=='audio' for s in meta['streams'])
 def ff(p,*opts):
  run('ffmpeg','-nostdin','-v','error','-i',src,*opts,p)
 build('preview.mp4',lambda p:ff(p,'-map','0:v:0','-map','0:a:0?','-vf',"scale='min(960,iw)':'min(960,ih)':force_original_aspect_ratio=decrease:force_divisible_by=2",'-c:v','libx264','-preset','veryfast','-crf','23','-pix_fmt','yuv420p','-threads','3','-c:a','aac'))
 if audio:
  wav=d/'speech.wav'
  build(wav.name,lambda p:ff(p,'-map','0:a:0','-ac','1','-ar','16000'))
  def timeline(p):
   log=subprocess.run(['ffmpeg','-nostdin','-i',wav,'-af','silencedetect=n=-38dB:d=0.65','-f','null','-'],capture_output=True,text=True,check=True).stderr
   cuts=[];last=0
   for x,y in zip(*[re.findall('silence_'+k+r': ([0-9.]+)',log) for k in ['start','end']]):
    cuts.append([last,float(x)+.18]);last=float(y)-.18
   cuts.append([last,float(meta['format']['duration'])])
   save(p,{'source_sha256':key,'review_only_seconds':cuts})
  build('timeline.json',timeline)
  if args.speech:
   if not re.fullmatch(r'[A-Za-z0-9._-]+',args.model):raise ValueError('model')
   def transcribe(p):
    run('whisper',wav,'--language','ru','--model',args.model,'--word_timestamps','True','--output_format','all','--output_dir',p.parent,'--fp16','False')
    data=json.loads((p.parent/'speech.json').read_text())
    words=[dict(text=w['word'],startMs=round(w['start']*1000),endMs=round(w['end']*1000),timestampMs=None,confidence=w.get('probability')) for s in data['segments'] for w in s.get('words',[])]
    (p.parent/'speech.srt').replace(d/p.with_suffix('.srt').name)
    save(p,words)
   build('words-'+args.model+'.json',transcribe)
 if args.copy:
  with src.open('rb') as i,args.copy.open('xb') as o:shutil.copyfileobj(i,o)
  if digest(args.copy)!=key:raise ValueError('Copy mismatch')
 print(src.name,'cache' if hit else 'new',round(time.monotonic()-t,3),d)
src=args.source
if src.is_dir():
 if args.copy:a.error('copy requires one file')
 files=[p for p in src.iterdir() if p.suffix.lower() in ('.mp4','.mov','.mkv','.m4v','.mxf') and p.is_file()]
 if not files:a.error('No video')
 with ThreadPoolExecutor(1 if args.speech else 2) as pool:list(pool.map(prepare,files))
else:prepare(src)
