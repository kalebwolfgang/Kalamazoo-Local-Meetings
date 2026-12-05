"""pdfbudget_textcheck.py TXT_DIR OCR_DIR [MIN]: pages whose text layer words agree poorly with text recognition of the page image (share of the text layer's words of 4+ letters that recognition also found). A low share means a garbled text layer (doubled or split letters, lost ligatures) or a picture-only page; look at those pages and retype them from the image."""
import re, sys, os
t, o = sys.argv[1], sys.argv[2]; mn = float(sys.argv[3]) if len(sys.argv) > 3 else 0.85
W = re.compile(r'[A-Za-z]{4,}')
for f in sorted(os.listdir(t)):
    if not f.endswith('.txt') or not os.path.exists(f'{o}/{f}'): continue
    a = [w.lower() for w in W.findall(open(f'{t}/{f}', encoding='utf-8').read())]
    b = set(w.lower() for w in W.findall(open(f'{o}/{f}', encoding='utf-8').read()))
    if len(a) < 15: continue
    share = sum(1 for w in a if w in b) / len(a)
    if share < mn: print(f[:-4], f'{share:.2f}', len(a), 'words;', ' '.join([w for w in a if w not in b][:12]))
