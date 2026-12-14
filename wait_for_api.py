"""Wait for the local backend API to become ready."""
import sys,time,urllib.request
for attempt in range(40):
    try:
        with urllib.request.urlopen('http://127.0.0.1:8000/api/health',timeout=2) as r:
            if r.status==200:print('Backend ready.');sys.exit(0)
    except Exception:time.sleep(.5)
print('Backend did not become healthy; check the Backend terminal for errors.')
sys.exit(1)
