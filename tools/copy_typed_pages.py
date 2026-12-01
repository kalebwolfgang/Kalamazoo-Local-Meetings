"""copy_typed_pages.py FROM_PACKET_DIR TO_PACKET_DIR OFFSET TO_TOTAL_PAGES PAGE [PAGE ...]
Copy hand-typed page text (and map summaries) from an earlier packet to a later one that repeats the same attachment.
OFFSET is (page in the new packet) minus (page in the old packet). PAGE numbers are pages in the NEW packet.
The "Page N of M" footer is rewritten for the new packet. Compare the pages first (text with page numbers removed, and scans as images),
then log the copy in the new packet's corrections.txt."""
import sys, os, re, glob, subprocess
src, dst, off, total = sys.argv[1], sys.argv[2], int(sys.argv[3]), sys.argv[4]
bodies = {}
for f in glob.glob(os.path.join(src, '*.txt')):
    s = open(f, encoding='utf-8').read()
    for m in re.finditer(r'--- packet page (\d+) ---\n(.*?)(?=\n--- packet page \d+ ---|\Z)', s, re.S):
        bodies[int(m.group(1))] = m.group(2).strip('\n')
tools = os.path.dirname(os.path.abspath(__file__))
for p in map(int, sys.argv[5:]):
    b = bodies[p - off]
    b = re.sub(rf'Page {p - off} of \d+', f'Page {p} of {total}', b)  # only the packet footer for this page
    tmp = f'/tmp/copy_typed_{p}.txt'; open(tmp, 'w', encoding='utf-8').write(b)
    print(subprocess.run(['python3', os.path.join(tools, 'typein.py'), dst, str(p), tmp], capture_output=True, text=True).stdout.strip())
