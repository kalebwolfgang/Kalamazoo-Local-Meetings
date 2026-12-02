"""fixf.py FILE : join words the PDF text layer split around the letter f ("f rom" -> "from", "staf f" -> "staff").
Only joins pairs where the joined word is in the list below, so real words ("of the", "if board") are left alone."""
import os, re, sys
W = set("""from for full fully forward forth format fill familiarize staff off reflect life information clarified clarify
 february first further following follow follows final finally form forms formal free friday fine find finding found fair
 file filed filing focus focused facts fact faith funds fund funding feel feels felt field few force forced offer offered
 office officer officers official afford affordable effort efforts effective after before refer referred referral define
 defined identify identified certified notified notify specific specifically benefit benefits safety staffing self differ
 difference different difficult conflict conference confident confirm confirmed inform informed informal profile profit
 if of off often""".split())
p = sys.argv[1]; s = open(p, encoding="utf-8").read()
head, body = (s.split("\n\n", 1) + [""])[:2] if s.startswith("#") else ("", s)
W |= set(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "fwords.txt")).read().split()) | {"griffin","fliers"}
ok = lambda w: w.lower() in W
body = re.sub(r"\b([A-Za-z]+) f ([a-z]+)\b", lambda m: m.group(1) + "f" + m.group(2) if ok(m.group(1) + "f" + m.group(2)) else m.group(0), body)
body = re.sub(r"(?<![A-Za-z])f ([a-z]+)\b", lambda m: "f" + m.group(1) if ok("f" + m.group(1)) else m.group(0), body)
body = re.sub(r"\b([A-Za-z]+) f\b", lambda m: m.group(1) + "f" if ok(m.group(1) + "f") and not ok(m.group(1)) or m.group(1).lower() in ("of",) and False else m.group(0), body)
body = re.sub(r"\b([A-Za-z]+)f ([a-z]+)\b", lambda m: m.group(1) + "f" + m.group(2) if ok(m.group(1) + "f" + m.group(2)) and (m.group(1) + "f").lower() not in ("of", "if", "off") else m.group(0), body)
body = body.replace("ADJOURNME NT", "ADJOURNMENT")
open(p, "w", encoding="utf-8").write((head + "\n\n" if head else "") + body)
