"""Public data only. No private API, credential helper or project code execution."""
import subprocess, json, os, re, tempfile, urllib.request, urllib.error
from pathlib import Path
from datetime import datetime, timezone
from collections import Counter

OWNER='jonathandu07'
IDS=[1016930355,793439189,570484743,600491151,535352266,870108979]
EXT={'py':'Python','js':'JavaScript','ts':'TypeScript','html':'HTML','css':'CSS','scss':'SCSS','vue':'Vue','php':'PHP','ps1':'PowerShell','sh':'Shell','sql':'SQL'}
KNOWN='django flask fastapi vue vite tailwindcss htmx react bootstrap pygame pyqt5 kivy numpy pandas symfony scrapy beautifulsoup4 requests'.split()

class Direct(urllib.request.HTTPRedirectHandler):
    def redirect_request(self,*args): return None

def api(path):
    try:
        req=urllib.request.Request('https://api.github.com/'+path,headers={'User-Agent':'public-portfolio-2027'})
        with urllib.request.build_opener(Direct).open(req,timeout=18) as res:
            return json.load(res)
    except urllib.error.HTTPError as e:
        if e.code in (404,410,451):return None
        raise

def scan(folder, today):
    def git(*args):
        return subprocess.check_output(['git','-C',folder,*args],stderr=subprocess.DEVNULL,timeout=90)
    days=Counter()
    hours=Counter()
    seen=set()
    for line in git('log','--format=%H %ct','--since=370 days').decode().splitlines():
        sha,ts=line.split()
        t=datetime.fromtimestamp(int(ts),timezone.utc)
        d=(today-t.date()).days
        if 0<=d<365 and sha not in seen:
            days[d]+=1
            hours[t.weekday()*24+t.hour]+=1
            seen.add(sha)
    history={}
    stamp=None
    for part in git('log','--format=STAMP:%ct','--name-only','-z').split(b'\0'):
        part=part.lstrip(b'\n')
        if re.fullmatch(b'STAMP:[0-9]+',part):
            stamp=datetime.fromtimestamp(int(part[6:]),timezone.utc).date()
            continue
        file=part.decode(errors='replace').lower()
        lang=EXT.get(file.split('.')[-1])
        if not lang or not stamp or set(file.split('/'))&{'node_modules','dist','vendor','venv','.venv','build','__pycache__'} or '.min.' in file:continue
        row=history.setdefault(lang,[str(stamp),str(stamp),0,0])
        row[0]=min(row[0],str(stamp))
        row[1]=max(row[1],str(stamp))
        age=(today-stamp).days
        if 0<=age<60:row[2+age//30]+=1
    lines=Counter()
    tech=set()
    for entry in git('ls-tree','-rlz','HEAD').split(b'\0'):
        if not entry:continue
        info,n=entry.split(b'\t',1)
        mode,kind,obj,size=info.split()
        name=n.decode(errors='replace').lower()
        if kind!=b'blob' or not mode.startswith(b'100') or int(size)>1000000:continue
        if set(name.split('/'))&{'node_modules','dist','vendor','venv','.venv','build','__pycache__'} or '.min.' in name:continue
        lang=EXT.get(name.split('.')[-1])
        manifest=name.split('/')[-1] in ('requirements.txt','package.json','pyproject.toml','composer.json')
        if not (lang or manifest):continue
        raw=git('cat-file','blob',obj.decode())
        if b'\x00' in raw:continue
        if lang:lines[lang]+=len(raw.splitlines())
        if manifest:
            tokens=set(re.findall('[a-z0-9]+',raw.decode(errors='ignore').lower()))
            tech.update(tokens.intersection(KNOWN))
    return dict(history=history,days=dict(days),hours=dict(hours),lines=dict(lines),tech=sorted(tech))

def collect(today):
    result=[]
    for ident in IDS:
        meta=api(f'repositories/{ident}')
        if not meta or meta.get('visibility')!='public' or meta['private'] or meta['id']!=ident or meta['owner']['login']!=OWNER:continue
        name=meta['name']
        if not re.fullmatch(r'[a-zA-Z0-9_.-]+',name):continue
        path=f'repos/{OWNER}/{name}'
        rel=api(path+'/releases/latest') or {}
        jobs=(api(path+'/actions/runs?per_page=1') or {}).get('workflow_runs',[])
        item=dict(id=ident,name=name,stars=int(meta['stargazers_count']),forks=int(meta['forks_count']),updated=meta['pushed_at'][:10],created=meta['created_at'][:10],archived=meta['archived'],license=(meta.get('license') or {}).get('spdx_id','—'),release=(rel.get('published_at') or '—')[:10],ci=(jobs[0].get('conclusion') or '…') if jobs else '—')
        with tempfile.TemporaryDirectory() as repo:
            env={'PATH':os.environ['PATH'],'GIT_CONFIG_NOSYSTEM':'1','GIT_CONFIG_GLOBAL':os.devnull,'GIT_TERMINAL_PROMPT':'0'}
            subprocess.run(['git','-c','http.followRedirects=false','clone','--bare','--single-branch','--no-tags',f'https://github.com/{OWNER}/{name}.git',repo],env=env,check=True,timeout=120,capture_output=True)
            item.update(scan(repo,today))
        result.append(item)
    return result
