cd /home/claude/w/2026-12-07/bus
for p in $(cat ocr2/pages.lst); do
  [ -f ocr2/$p.txt ] && continue
  pdftoppm -r 400 -gray -png -f $p -l $p raw/packet.pdf ocr2/p$p -singlefile 2>/dev/null
  tesseract ocr2/p$p.png ocr2/$p --psm 6 -l eng >/dev/null 2>&1
  rm -f ocr2/p$p.png
done
echo done > ocr2/finished
