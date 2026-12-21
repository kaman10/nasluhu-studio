"""Render a review cut from the original. Only for a single recording with audio."""
import sys,json,hashlib,subprocess,pathlib
src,plan,out=map(pathlib.Path,sys.argv[1:])
data=json.loads(plan.read_text())
h=hashlib.sha256()
with src.open('rb') as f:
 for b in iter(lambda:f.read(4194304),b''):h.update(b)
if h.hexdigest()!=data['source_sha256']:raise ValueError('Wrong original')
cuts=data['review_only_seconds']
if not cuts:raise ValueError('Empty plan')
filters=[];pairs=''
for i,(x,y) in enumerate(cuts):
 if not 0<=float(x)<float(y)<1e7:raise ValueError('Bad range')
 for k in ('v','a'):
  filters.append('[0:'+k+':0]'+('a' if k=='a' else '')+'trim='+str(float(x))+':'+str(float(y))+','+('a' if k=='a' else '')+'setpts=PTS-STARTPTS['+k+str(i)+']')
 pairs+=f'[v{i}][a{i}]'
filters.append(pairs+f'concat=n={len(cuts)}:v=1:a=1[v][a]')
subprocess.run(['ffmpeg','-v','error','-nostdin','-n','-i',src,'-filter_complex',';'.join(filters),'-map','[v]','-map','[a]','-c:v','libx264','-preset','veryfast','-crf','19','-c:a','aac','-b:a','192k',out],check=True)
