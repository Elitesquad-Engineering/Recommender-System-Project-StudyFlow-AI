"""StudyFlow local release verification - use after startup on Windows.
Does not modify student records. Pytest uses separate temporary databases.
"""
from __future__ import annotations
import os, sys, json, subprocess, urllib.request, tempfile, shutil, datetime
from pathlib import Path
ROOT=Path(__file__).resolve().parent
OUT=ROOT/'verification_results';OUT.mkdir(exist_ok=True)
results=[]

def check(name,command,timeout=180,env=None):
    try:
        completed=subprocess.run(command,cwd=ROOT,env=env,capture_output=True,text=True,timeout=timeout)
        detail=(completed.stdout+'\n'+completed.stderr).strip()[-4000:]
        status='PASSED' if completed.returncode==0 else 'FAILED'
    except (OSError,subprocess.TimeoutExpired) as exc:
        status='BLOCKED';detail=str(exc)
    results.append({'test':name,'status':status,'details':detail})
    print(f'[{status}] {name}')
    if status!='PASSED':print(detail[-1000:])

def main():
    print('StudyFlow AI - Release verification')
    print('Python:',sys.version.split()[0]);print('Project:',ROOT)
    check('Python dependencies',[sys.executable,'-c','import fastapi, sklearn, pandas, fitz, pytest, httpx, pptx, docx, multipart'])
    with tempfile.TemporaryDirectory(prefix='studyflow_qa_') as folder:
        environment=os.environ.copy();environment['STUDYFLOW_DB']=str(Path(folder)/'isolated_verification.sqlite3')
        environment['PYTHONPATH']=str(ROOT)
        check('Backend unit, mathematical, API and security regression tests',
              [sys.executable,'-m','pytest','tests','-q','--disable-warnings'],timeout=240,env=environment)
    try:
        with urllib.request.urlopen('http://127.0.0.1:8000/api/health',timeout=5) as response:
            body=json.loads(response.read(8000))
        status='PASSED' if body.get('status')=='ok' else 'FAILED'
        detail='Local backend health: '+str(body)
    except Exception as exc:
        status='BLOCKED';detail='API not reachable. Start StudyFlow first. '+str(exc)
    results.append({'test':'Running backend health check','status':status,'details':detail});print(f'[{status}] Running backend health check')
    node=shutil.which('npm') or shutil.which('npm.cmd')
    if node:
        check('Production frontend build',[node,'run','build','--prefix','frontend'],timeout=240)
    else:
        results.append({'test':'Production frontend build','status':'BLOCKED','details':'Node/npm unavailable. Install free Node.js 22.'})
        print('[BLOCKED] Production frontend build')
    statuses=[r['status'] for r in results]
    outcome='READY FOR LOCAL DEMONSTRATION (TESTED CHECKS ONLY)' if all(s=='PASSED' for s in statuses) else 'NOT FULLY VERIFIED - CHECK FAILED OR BLOCKED STEPS'
    when=datetime.datetime.now(datetime.timezone.utc).isoformat()
    txt='StudyFlow AI verification - '+when+'\n'+outcome+'\n\n'
    for r in results:txt+=f"{r['test']}: {r['status']}\n{r['details']}\n\n"
    path=OUT/'latest_verification.txt';path.write_text(txt,encoding='utf-8')
    (OUT/'latest_verification.json').write_text(json.dumps({'time':when,'overall':outcome,'results':results},indent=2),encoding='utf-8')
    print('\n'+outcome+'\nReport:',path)
    return 0 if all(s=='PASSED' for s in statuses) else 1

if __name__=='__main__':raise SystemExit(main())
