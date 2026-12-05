"""mincmp.py POSTED_MINUTES.pdf PACKET_COPY.txt : word-by-word diff of posted minutes against the copy in an approval packet (a split packet .txt file); packet page markers, # headers and [bracket] notes are left out, so only real wording differences and page footers show."""
import sys,subprocess,re,difflib
a=subprocess.run(['pdftotext','-layout',sys.argv[1],'-'],capture_output=True,text=True).stdout
b=open(sys.argv[2],encoding='utf-8').read()
b='\n'.join(l for l in b.splitlines() if not l.startswith('# ') and not l.startswith('--- packet page') and not l.startswith('['))
def words(t): return re.findall(r"\S+",t)
A,B=words(a),words(b)
sm=difflib.SequenceMatcher(None,A,B,autojunk=False)
n=0
for op,i1,i2,j1,j2 in sm.get_opcodes():
    if op!='equal':
        n+=1; print(op,'POSTED:',' '.join(A[max(0,i1-3):i2+3]),'| PACKET:',' '.join(B[max(0,j1-3):j2+3]))
print('words',len(A),len(B),'differences',n)
