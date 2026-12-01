"""Helpers for writing a meeting's spreadsheets from a short Python script.

    import sys; sys.path.insert(0, 'PATH/TO/tools'); from rowhelpers import *
    ai(OUT, DATE, MEETING, [row('G1', '*', 'Consent agenda', 'Approved', '7-0', ...), ...])
    pc(OUT, DATE, MEETING, ['General public comment|1|Name|City resident||summary|0:10:00|time note|3', ...])
    tags(OUT, ['General public comment|1|Housing|exact quote|note', ...])

row() builds the 16 pipe-separated fields write_agenda_items.py expects and stops on a stray | or line break.
"""
import os, subprocess
T = os.path.dirname(os.path.abspath(__file__))
def row(item, title='*', section='', outcome='', vote='', no='', moved='', seconded='', res='', mdoc='', topics='',
        intro='', vote_at='', mpage='', ppages='', notes=''):
    f = [item, title, section, outcome, vote, no, moved, seconded, res, mdoc, topics, intro, vote_at, mpage, ppages, notes]
    for x in f: assert '|' not in x and '\n' not in x, x
    return '|'.join(f)
def run(args, lines):
    r = subprocess.run(['python3'] + args, input='\n'.join(lines) + '\n', capture_output=True, text=True)
    print(r.stdout, r.stderr)
def ai(out, date, meeting, rows): run([f'{T}/write_agenda_items.py', out, date, meeting, f'{out}/agenda.txt'], rows)
def pc(out, date, meeting, rows): run([f'{T}/write_public_comment.py', out, date, meeting], rows)
def tags(out, rows): run([f'{T}/write_topics.py', out], rows)
def cc(out, date, meeting, rows): run([f'{T}/write_commissioner_comments.py', out, date, meeting], rows)
