#!/usr/bin/env python3
"""Builds the downloadable voice pack (files/ + voices.json) from the original CC0 recordings in SRC.
iOS file: first 29 s, mono 22.05 kHz 16-bit PCM wav (iOS notification sound limit is 30 s).
Android file: first 120 s mp3 mono 64 kbps. Preview: first 29 s mp3 mono 64 kbps.
usage: build.py SRC_DIR OUT_DIR"""
import subprocess,hashlib,json,sys,os
SRC,OUT=sys.argv[1],sys.argv[2];os.makedirs(OUT+'/files',exist_ok=True)
V=[
 dict(id='aishatu',src='aishatu.ogg',name='مؤذّن — تسجيل Aishatu98',place='تسجيل أذان قصير (٤٢ ثانية)',author='Aishatu98 (Wikimedia Commons)',source='https://commons.wikimedia.org/wiki/File:Adhan.ogg'),
 dict(id='jerkysynth',src='fs_470778.mp3',name='أذان — تسجيل جيركي سينث',place='تسجيل ميداني من الشارع',author='jerkysynth (Freesound)',source='https://freesound.org/people/jerkysynth/sounds/470778/'),
 dict(id='oman',src='fs_682084.mp3',name='أذان — جبل شمس، عُمان',place='تسجيل ميداني في الجبل',author='denkmal (Freesound)',source='https://freesound.org/people/denkmal/sounds/682084/'),
 dict(id='jerusalem',src='fs_239921.mp3',name='أذان — القدس الشرقية',place='تسجيل ميداني، عدة مساجد',author='nikitralala (Freesound)',source='https://freesound.org/people/nikitralala/sounds/239921/'),
 dict(id='abudhabi',src='fs_331518.mp3',name='أذان — أبوظبي',place='تسجيل ميداني مع صدى',author='nikitralala (Freesound)',source='https://freesound.org/people/nikitralala/sounds/331518/'),
 dict(id='cairo_park',src='fs_683120.mp3',name='أذان — حديقة الأزهر، القاهرة',place='تسجيل ميداني مع صوت مية',author='AhmadAiuby (Freesound)',source='https://freesound.org/people/AhmadAiuby/sounds/683120/'),
]
def ff(*a):subprocess.run(['ffmpeg','-loglevel','error','-y',*a],check=True)
def sha(p):return hashlib.sha256(open(p,'rb').read()).hexdigest()
out=[]
for v in V:
    s=f"{SRC}/{v['src']}";i=f"files/{v['id']}-ios.wav";a=f"files/{v['id']}-android.mp3";p=f"files/{v['id']}-preview.mp3"
    ff('-i',s,'-t','29','-af','afade=t=out:st=27:d=2','-ac','1','-ar','22050','-c:a','pcm_s16le',f"{OUT}/{i}")
    ff('-i',s,'-t','120','-af','afade=t=out:st=117:d=3','-ac','1','-b:a','64k',f"{OUT}/{a}")
    ff('-i',s,'-t','29','-af','afade=t=out:st=27:d=2','-ac','1','-b:a','64k',f"{OUT}/{p}")
    out.append(dict(id=v['id'],name=v['name'],place=v['place'],license='CC0 1.0 (ملك عام)',author=v['author'],source=v['source'],bytes=os.path.getsize(f"{OUT}/{i}"),
      ios=dict(url=i),android=dict(url=a,mime='audio/mpeg',ext='mp3'),preview=p,sha256_ios=sha(f"{OUT}/{i}"),sha256_android=sha(f"{OUT}/{a}")))
json.dump(dict(version=1,voices=out),open(OUT+'/voices.json','w'),ensure_ascii=False,indent=1)
print(len(out),'voices')
