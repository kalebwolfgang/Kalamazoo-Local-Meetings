# Example tables script for one Civil Rights Board meeting (June 5, 2024), kept as a model: copy it to the scratch folder,
# change OUT, D and the rows, then pass it to tools/finish_board_meeting.sh. Uses row/ai/pc/tags/cc from tools/rowhelpers.py.
import sys, os; sys.path.insert(0, '/home/claude/kalamazoo-local-meetings/tools'); from rowhelpers import *
OUT = sys.argv[1] if len(sys.argv) > 1 else "/home/claude/w/2024-06-05/regular/out"; D = "2024-06-05"; M = "Regular Meeting"
U = 'The minutes say the motion passed by unanimous vote; count is the 4 members present (Director Sims excused).'
ai(OUT, D, M, [
 row('1', 'Call to Order', 'Call to order/roll call', 'Called to order at 5:02 p.m. by Chair Phason', topics='Procedural', intro='0:04:50', mpage='1'),
 row('2', 'Roll Call', 'Call to order/roll call', '4 of 5 members present; Director Sims excused', topics='Procedural', intro='0:05:06', mpage='1', notes='Commissioner Hoffman (ex officio) was also excused (minutes and video).'),
 row('3', 'Adoption of Agenda', 'Adoption of agenda', 'Adopted as printed', '4-0', moved='Madison Lukeman', seconded='Pamela Burpee', topics='Procedural', intro='0:05:56', vote_at='0:06:34', mpage='1', notes=U),
 row('4', 'Approval of Minutes', 'Approval of minutes', 'Approved: minutes of April 3, 2024', '4-0', moved='Madison Lukeman', seconded='Pamela Burpee', topics='Procedural', intro='0:06:42', vote_at='0:07:18', mpage='1', notes=U + ' Seconder from the minutes; the captions do not name the seconder.'),
 row('5', 'Public Announcements and Communications', 'Communications', 'None', topics='Procedural', intro='0:07:37', mpage='1'),
 row('6a', 'Addition of expanding Civil Rights Board applicants (to include non-city residents)', 'Discussion topics/action items', 'Discussed; no vote', topics='Government Operations', intro='0:07:56', mpage='1',
     notes='The bylaws allow up to two members who are not city residents; the board discussed allowing a third.'),
 row('6b', 'Edited Ordinance Discussion', 'Discussion topics/action items', 'Approved: draft ordinance sent to the City Attorney\'s office for review', '4-0', moved='Cathy Phason', seconded='Madison Lukeman', topics='Civil Rights and Equity', intro='0:16:54', vote_at='0:31:49', mpage='1',
     notes=U + ' Possible staff record issue: the minutes say Chair Phason made the motion; on video the motion is made by "director Burpee" (0:31:32). The minutes are followed here; see info.txt.'),
 row('7', 'Public Comments', 'Public comment', '2 speakers', topics='Procedural', intro='0:32:14', mpage='1'),
 row('8', 'Board member comments', 'Board member comments', 'Comments made', topics='Procedural', intro='0:36:49', mpage='1-2', notes='The minutes record these as "Miscellaneous Board Comments"; "Closing Comments: None".'),
 row('9', 'Adjournment', 'Adjournment', 'Adjourned at 5:37 p.m.', 'voice vote', topics='Procedural', intro='0:40:00', vote_at='0:40:18', mpage='2',
     notes='The captions and the minutes do not name the mover or seconder.'),
])
pc(OUT, D, M, [
 'Public comment|1|Lewis Smith|not stated||Thanked the subcommittee; excited for the education portion; hopes it includes books or written materials for community members|0:32:58|Captions: "lisis Smith". The board chair later thanks "attorney Lewis" (0:38:53)|1',
 'Public comment|2|Tobi Hanna-Davis|not stated|ISAAC|Thanked the board for getting the ordinance through; suggested including applicants from local municipalities with a vested interest in the city|0:34:18|Captions: "Toby Hannah Davies" (not confirmed). The minutes spelling is used|1',
])
tags(OUT, [
 'Public comment|1|Civil Rights and Equity|it is my hope that you will consider that the city will|Education on the ordinance',
 'Public comment|1|Housing|and maybe even come up with just a book for landlords tenants|A handbook for landlords and tenants; mentioned the county housing millage',
 'Public comment|2|Civil Rights and Equity|Equity ordinance and we\'re very grateful to you for um getting there today|Thanked the board for the ordinance draft',
 'Public comment|2|Government Operations|who live in surrounding municipalities probably who have vested interest in the cities|Open the two vacant seats to people from nearby municipalities',
])
cc(OUT, D, M, [
 'Madison Lukeman|Civil Rights and Equity|0:36:57|just want to say thank you to chair Phason uh for spearheading the uh subcommittee|Thanked the Chair, the DEI Director and staff for the ordinance work',
 'Sandra Calderon|Civil Rights and Equity|0:37:31|of those forums to get that Community input so thank you|Thanked everyone for the ordinance work; El Concilio is ready to share the information in Spanish. The captions do not name the speaker; the name is from the minutes (not confirmed)',
 'Pamela Burpee|Civil Rights and Equity|0:38:29|I just thank everybody again I think it was wonderful job thank|Thanked everyone. The captions do not name the speaker; the name is from the minutes (not confirmed)',
 'Cathy Phason|Civil Rights and Equity|0:38:35|thank you to Isaac being part of the fair housing ordinance|Thanked the subcommittee, ISAAC, staff and the board. The captions do not name the speaker; the name is from the minutes (not confirmed)',
 'Cathy Phason|Government Operations|0:39:24|handbook idea we\'ll think about what you said also as far as opening up the seats|Will consider the handbook idea and opening seats to non-residents. Name from the minutes (not confirmed)',
])
