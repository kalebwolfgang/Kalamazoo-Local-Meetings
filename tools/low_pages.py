"""low_pages.py PDF [MAX_WORDS=60] : list pages whose text layer has fewer than MAX_WORDS words (maps, drawings and scans hide here)."""
import sys, subprocess, re
pdf = sys.argv[1]; mx = int(sys.argv[2]) if len(sys.argv) > 2 else 60
n = int(re.search(r'Pages:\s+(\d+)', subprocess.run(['pdfinfo', pdf], capture_output=True, text=True).stdout).group(1))
out = []
for p in range(1, n + 1):
    w = len(subprocess.run(['pdftotext', '-f', str(p), '-l', str(p), pdf, '-'], capture_output=True, text=True).stdout.split())
    if w < mx: out.append(f'{p}({w})')
print(' '.join(out))
