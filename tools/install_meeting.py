"""install_meeting.py WORK_OUT_DIR DATE TYPE : copy a finished meeting's out/ folder into the archive (replacing the folder if it exists)."""
import sys, os, shutil
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import boards
src, date, typ = sys.argv[1:4]
root = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
dst = os.path.join(root, boards.current()['path'], date[:4], f'{date}-{typ}')  # BOARD picks the board (tools/boards.py)
if os.path.isdir(dst): shutil.rmtree(dst)
shutil.copytree(src, dst); print(dst); print(sorted(os.listdir(dst)))
