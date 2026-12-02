"""Write agenda-items.csv from stdin: item|title|section|outcome|vote|no_votes|moved|seconded|resolution|minutes_doc|topics|intro|vote_at|minutes_page|packet_pages|notes . usage: ai.py OUTDIR DATE MEETING [agenda.txt]  (title '*' = take full title from agenda)"""
import os, csv,sys,subprocess
import os as _os, sys as _sys
_sys.path.insert(0,_os.path.dirname(_os.path.abspath(__file__))); import boards
H="meeting_date,government,board,meeting,item,title,section,outcome,outcome_type,vote,no_votes,moved_by,seconded_by,resolution,amounts (from the title),other_party (from the title),minutes_document,topics (AI-assigned),categories,other_notes,introduced_at,introduced_link,vote_at,vote_link,minutes_page,packet_pages,related_items,notes".split(",")
# outcome_type, amounts and other_party are filled in by finish_tables.py; related_items by link_items.py
d,date,meeting=sys.argv[1:4]
T={}
if len(sys.argv)>4:
    T=dict(l.split('\t',1) for l in subprocess.run(['python3',os.path.join(os.path.dirname(os.path.abspath(__file__)),'agenda_titles.py'),sys.argv[4]],capture_output=True,text=True).stdout.splitlines())
rows=[]
for line in sys.stdin:
    if not line.strip(): continue
    p=line.rstrip('\n').split('|')
    assert len(p)==16, f'need 16 fields, got {len(p)}: {line[:60]}'
    it,ti,sec,out,vote,no,mv,sd,res,md,top,intro,va,mp,pp,notes=p
    if ti=='*': ti=T[it]
    elif ti.startswith('*'): ti=T[ti[1:]]
    rows.append({**{k:"" for k in H}, **dict(meeting_date=date, government=boards.current()["government"], board=boards.current()["board"], meeting=meeting, item=it, title=ti, section=sec, outcome=out, vote=vote, no_votes=no, moved_by=mv, seconded_by=sd, resolution=res, minutes_document=md, introduced_at=intro, vote_at=va, minutes_page=mp, packet_pages=pp, notes=notes), "topics (AI-assigned)": top})
w=csv.DictWriter(open(f'{d}/agenda-items.csv','w',newline='',encoding='utf-8'),fieldnames=H); w.writeheader(); w.writerows(rows)
print(len(rows))
