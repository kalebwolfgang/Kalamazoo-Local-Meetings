import sys; sys.path.insert(0,'/home/claude/kalamazoo-local-meetings/tools'); from rowhelpers import *
sys.path.insert(0,'.'); from pcdata import S
O='out'; D='2026-12-07'; M='Business Meeting'
NM='No minutes posted: mover, supporter and vote from the video (captions).'
C='Consent agenda'; R='Regular agenda'
def con(it,topics,pp,note=''):
    return row(it,'*',C,'Approved','7-0','','Commissioner Slaby','Commissioner Hess','','',topics,'','1:07:30','',pp,('Approved with the consent agenda (one roll call, 1:07:30 to 1:08:02). '+note).strip())
B10="Adopted in the same motion as H10 (Commissioner Praedel, supported by Commissioner Hess, 6-0; Commissioner Hoffman had left). "
rows=[
row('B1','*','Opening ceremony','Invocation given','','','','','','','Procedural','0:06:23','','','',
 'Not on video as printed: the Mayor said Reverend Mary Austin of First Congregational Church could not be there and that Chaplain Mays (as captioned; name not confirmed) would give the invocation (0:06:30 to 0:06:49). The invocation ran 0:06:57 to 0:09:02, followed by the Pledge of Allegiance (B2, 0:09:08). The Mayor said there were no proclamations (B4, 0:09:35).'),
row('C','Adoption of formal agenda','Adoption of formal agenda','Adopted as printed (no vote)','','','','','','','Procedural','0:10:21','','','',
 'The Mayor asked whether any consent item should move to the regular agenda (0:10:24). Commissioner Slaby said the request was for the regular agenda, not the consent agenda, and looked for it (0:10:41 to 0:10:44); no item was moved and the captions do not show what the request was. The Mayor said the agenda stands as is (0:11:11). No vote is heard. Commissioner Hess asked at H1 for a break after H7 (1:09:04), which was taken (2:24:07 to 2:41:49).'),
row('D','Communications','Communications','Report, no action','','','','','','','Policing; Federal and State Policy; Immigration','0:11:13','','','',
 'City Manager Hankins reported on the safeguards for the grant the Commission accepted at the November 23, 2026 special meeting (0:11:18 to 0:12:56): a reservation of rights letter objecting to the disputed grant conditions had been sent, and the finance staff had set up a way to make sure no funds would be drawn down without first coming back to the Commission.'),
con('G1','Contracts and Purchasing; Water and Utilities','8-9','The amount is $7,350. Kara, a public comment speaker, compared this item with the grant (0:38:30).'),
con('G2','Contracts and Purchasing; Water and Utilities','10-11'),
con('G3','Contracts and Purchasing; Government Operations','12-13','Staff record issue: the agenda title reads "for a new stand-by generators at two locations".'),
con('G4','Contracts and Purchasing; Water and Utilities','14-15','Staff record issue: the agenda title gives the amount as "135,725" with no dollar sign.'),
con('G5','Contracts and Purchasing; Budget and Taxes','16-18'),
con('G6','Contracts and Purchasing; Streets and Traffic Safety','19-20'),
con('G7','Contracts and Purchasing; Government Operations','21-22'),
con('G8','Contracts and Purchasing; Parks and Recreation','23-24','The title names "2025 Property Mowing" for a one-year extension in December 2026.'),
con('G9','Contracts and Purchasing; Streets and Traffic Safety','25-26'),
con('G10','Contracts and Purchasing; Water and Utilities','27-28'),
con('G11','Contracts and Purchasing; Streets and Traffic Safety','29-30'),
con('G12','Contracts and Purchasing; Water and Utilities','31-33'),
con('G13','Contracts and Purchasing; Water and Utilities','34-35'),
con('G14','Contracts and Purchasing; Streets and Traffic Safety','36-37'),
con('G15','Contracts and Purchasing; Environment and Climate; Parks and Recreation; Budget and Taxes','38-39'),
con('G16','Contracts and Purchasing; Streets and Traffic Safety','40-41'),
con('G17','Contracts and Purchasing; Streets and Traffic Safety','42-43'),
con('G18','Budget and Taxes','44-57'),
con('G19','Streets and Traffic Safety; Contracts and Purchasing','58-90'),
con('G20','Streets and Traffic Safety; Government Operations','91-94'),
con('G21','Housing; Economic Development; Environment and Climate','95-230'),
con('G22','Parks and Recreation; Budget and Taxes','231-242'),
con('G23','Parks and Recreation; Contracts and Purchasing','243-258'),
row('G24','*',C,'Approved','6-0, 1 abstaining','','Commissioner Slaby','Commissioner Hess','','','Homelessness; Housing; Labor and Workers','','1:07:30','','259-268',
 'Approved with the consent agenda (one roll call, 1:07:30 to 1:08:02). Mayor Anderson abstained on G24, saying the Mayor is employed at Integrated Services of Kalamazoo and does not personally benefit from the contract (1:07:39 to 1:07:55).'),
con('G25','Housing','269-282'),
con('G26','Housing; Neighborhoods','283-294'),
con('G27','Water and Utilities; Environment and Climate; Contracts and Purchasing','295-319'),
con('G28','Water and Utilities; Environment and Climate; Contracts and Purchasing','320-349'),
con('G29','Streets and Traffic Safety; Contracts and Purchasing','350-437'),
con('G30','Streets and Traffic Safety; Contracts and Purchasing','438-450'),
con('G31','Water and Utilities; Contracts and Purchasing','451-526','A first reading; the purchase is on the December 21, 2026 regular agenda (H2) for approval.'),
row('H1','*',R,'Approved','7-0','','Commissioner Slaby','Vice Mayor Duncan','','','Housing; Economic Development','1:08:18','1:10:41','','527-557',
 NM+' No staff report; the Mayor said the Commission had a presentation on the development some months earlier and a representative of the project was present (1:08:42 to 1:09:01). No questions or public comment. Commissioner Slaby spoke in favor (1:10:03 to 1:10:28).'),
row('H2','*',R,'Approved','7-0','','Vice Mayor Duncan','Commissioner Slaby','','','Contracts and Purchasing; Water and Utilities','1:10:55','1:11:57','','558-559',NM+' No staff report, questions or public comment.'),
row('H3','*',R,'Approved','7-0','','Vice Mayor Duncan','Commissioner Slaby','','','Contracts and Purchasing; Water and Utilities','1:12:22','1:13:24','','560-561',NM+' No staff report, questions or public comment.'),
row('H4','*',R,'Approved','7-0','','','Commissioner Hoffman','','','Contracts and Purchasing; Streets and Traffic Safety','1:13:39','1:14:34','','562-563',
 'No minutes posted: vote from the video (captions). The mover is not clear: the captions read "Motion made by Christian court. Hoffman SLA supported by Commissioner Hoffman" (1:14:14 to 1:14:20), so the mover may be Commissioner Slaby (not confirmed). No staff report, questions or public comment.'),
row('H5','*',R,'Approved','7-0','','Commissioner Hess','Commissioner Wilson','','','Streets and Traffic Safety; Contracts and Purchasing; Water and Utilities','1:14:43','1:24:09','','564-565',
 NM+' Commissioner Praedel asked Public Services Director Baker about the change order (1:15:07 to 1:23:21): Director Baker said MDOT contracts are written for the engineer\'s estimate and paid on actual quantities; the project cost was estimated at about $19 million when a $16 million contract was recommended, and this $2.8 million change order covers the difference, funded mostly by water, with some wastewater and streets bond funds; the middle section of Kalamazoo Avenue should be done by fall 2027, when the arena opens. No public comment.'),
row('H6','*',R,'Adopted','7-0','','Commissioner Hoffman','Commissioner Hess','','','Water and Utilities; Budget and Taxes','1:24:20','2:21:56','','566-571',
 NM+' Public Services Director Baker presented the 2027 water and wastewater rates for H6 and H7 together (1:25:16 to 1:33:48; slides not posted, see audit.csv). Questions: Vice Mayor Duncan (1:33:59, commercial rates), Commissioner Slaby (1:36:31 to 1:53:26, why rates fund the projects, among other things), Commissioner Hess (1:53:29 to 2:02:22) and Commissioner Praedel (2:02:22 to 2:20:30). The Mayor mentioned the Utility Policy Committee\'s public meetings (2:20:44). No public comment (2:21:15). The ordinance number is not given on video.'),
row('H7','*',R,'Adopted','7-0','','Vice Mayor Duncan','Commissioner Praedel','','','Water and Utilities; Budget and Taxes','2:22:13','2:23:24','','572-635',
 NM+' The H6 presentation covered this item too (2:22:18). The captions name the supporter as "Bishop Praedel" (2:23:13). No questions or public comment. The Commission took a break after the vote (2:24:07 to 2:41:49); when it returned, the Mayor said Commissioner Hoffman had left and would not return (2:41:56).'),
row('H8','*',R,'Approved','4-1, 1 abstaining','Commissioner Slaby','Commissioner Hess','Commissioner Wilson','','','Budget and Taxes; Housing; Youth and Education; Environment and Climate; Neighborhoods','2:42:13','3:19:33','','636-643',
 'No minutes posted: mover, supporter and vote from the video (captions). Commissioner Praedel abstained "because of my employer" (3:19:33). Commissioner Slaby\'s answer is captioned "Commissioner sabe. Now" (3:19:33); it is read here as a no (judgment call; the captions are not confirmed). Commissioner Hoffman had left (absent). No staff report. Commissioner Slaby asked about the Foundation for Excellence projects (2:42:45 to 3:15:31); CFO Steve Vicenzi read the list of aspirational projects (2:44:06 to 2:45:24), and Steve Brown of the Foundation for Excellence (2:50:39) and Christina Anderson (introduced on video as interim director of CPED and City Planner, 3:06:48) answered questions about the review process and a neighborhood project. In discussion Commissioner Slaby asked that sustainability work get dedicated funding, possibly through the FFE (3:16:23 to 3:19:20). No public comment (3:15:54).'),
row('H9','*',R,'Approved','6-0','','Commissioner Hess','Commissioner Praedel','','','Budget and Taxes; Government Operations','3:19:54','3:22:03','','644-651',
 NM+' Commissioner Slaby asked whether this overlaps with the $600,000 administrative line in the FFE budget; CFO Vicenzi said they are separate, and that the FFE has a staff of one and relies on City HR, accounting and administration (3:21:02 to 3:21:55). Commissioner Hoffman had left (absent). No public comment.'),
row('H10','*',R,'Adopted','6-0','','Commissioner Praedel','Commissioner Hess','','','Budget and Taxes','3:22:20','3:45:44','','652-674',
 NM+' One motion adopted H10 and H10a to H10i together (3:38:21). No staff report; staff answered questions: Commissioner Praedel (3:24:25), Commissioner Slaby (3:25:53 to 3:37:30, among them speed humps, snow removal funded by ARPA interest, and a sustainability budget). In discussion Commissioner Slaby asked for a budget presented by department for 2028 and described a possible full-time resource navigator position for residents afraid to seek City services after the grant vote, as a 2027 budget amendment (3:38:40 to 3:45:33). Commissioner Hoffman had left (absent). No public comment. The resolution number is not given on video.'),
]
for x,pp in zip('abcdefghi',['675-678','679-681','682-684','685-687','688-690','691-694','695-707','708-713','714-718']):
    rows.append(row('H10'+x,'*',R,'Adopted' if x in 'ghi' else 'Approved','6-0','','Commissioner Praedel','Commissioner Hess','','','Budget and Taxes','','3:45:44','',pp,B10.strip()))
rows+=[
row('Added','Motion to amend the 2026 meeting schedule to cancel the December 14, 2026 Committee of the Whole meeting','Regular agenda (added at the meeting)','Approved','6-0','','Vice Mayor Duncan','Commissioner Praedel','','','Procedural; Budget and Taxes','3:46:02','3:48:12','','',
 'Not a printed agenda item. '+NM+' The Mayor said the 2026 schedule had a Committee of the Whole meeting on Monday, December 14, originally planned as the public work session on the 2027 budget, which had just been adopted (3:46:02 to 3:46:43). Commissioner Slaby noted the work session and public hearing had already been held (3:47:06 to 3:47:22). City Attorney Leal said it was a regular agenda item, so public comment was invited; none (3:47:24 to 3:48:05). Commissioner Hoffman had left (absent). CivicClerk lists the December 14, 2026 meeting as "City Commission Budget Work Session - CANCELLED", with a cancellation notice dated December 8 (see meeting-list.csv).'),
row('I1','*','Reports and legislation','Report, no action','','','','','','','Contracts and Purchasing; Homelessness; Zoning and Land Use; Environment and Climate','3:48:24','','','',
 'City Manager Hankins referred to a report handed out to the Commission (3:48:37; not posted, see audit.csv) and reported: early figures on the revised purchasing policy (about 3,700 purchase orders under $100,000 a year, about 500 more staff hours a year for review, and about 90 items a year that would need Commission approval, with an example of time-sensitive aerial photos after a flood), winter shelter use (38% at the Gospel Mission and 55% at Ministry with Community), and a community meeting on zoning for data centers and battery energy storage on Tuesday, December 15, 7:00 to 9:00 p.m. at the Crosstown community room. Commissioner Slaby asked whether that meeting would be recorded (3:53:36).'),
row('M','Commissioner comments','Commissioner comments','Comments made','','','','','','','Procedural','3:54:21','','','',
 'See commissioner-comments.csv: Vice Mayor Duncan (3:54:21), Commissioner Slaby (3:57:06), Commissioner Praedel (4:01:14), Commissioner Hess (4:06:04) and the Mayor (4:08:00). Vice Mayor Duncan asked for an Open Meetings Act presentation at an upcoming Committee of the Whole and a later discussion of information sessions; the Commission agreed without a vote (3:55:55 to 3:56:47). Commissioner Wilson did not speak. The Mayor adjourned at 4:19:35.'),
]
ai(O,D,M,rows)
pc(O,D,M,[f'{s[0]}|{i+1}|{s[1]}|{s[2]}|{s[3]}|(no minutes posted)|{s[4]}|{s[5]}|' for i,s in enumerate(S)])
tags(O,[f'{s[0]}|{i+1}|{t}|{q}|{n}' for i,s in enumerate(S) for (t,q,n) in s[6]])
cc(O,D,M,[
'Drew Duncan|Public Access and Transparency|3:55:21|a presentation at a upcoming Cal meeting|Said there were concerns about information sessions with Commissioners and asked for an Open Meetings Act presentation at a Committee of the Whole meeting, then a discussion of how information sessions should work and be shared with the public. The captions read "Cal meeting" for the Committee of the Whole.',
'Jacqueline Slaby|Zoning and Land Use|3:57:13|Had approved the moratorium that also included crypto mining|Asked that the December 15 data center and battery storage meeting also cover crypto mining, and that its promotion say the City cannot legally ban these uses.',
'Jacqueline Slaby|Budget and Taxes|3:59:49|I\'m excited that the budget|Welcomed adopting the budget before 2027.',
'Jacqueline Slaby|Immigration|4:00:04|potential resource navigator role|Returned to the resource navigator idea and community care in response to residents\' fear after the grant vote.',
'Chris Praedel|Elected Official Conduct|4:02:25|Apologize to you. Commissioner S slatey for some comments I made at the last meeting|Apologized publicly to Commissioner Slaby for remarks at the previous meeting.',
'Chris Praedel|Budget and Taxes|4:03:55|We just passed a 328 million budget for fiscal year 27|Thanked staff for the budget process and listed priorities in the $328 million budget: an operational review, housing, blight elimination, Northside flooding, roads, forestry, youth programs, parks, sidewalks and infrastructure.',
'Jeanne Hess|Food Access|4:06:15|distributing a hundred food baskets|Thanked Veterans First and the State Representative\'s office for 100 food baskets, and the shop with a senior event.',
'Jeanne Hess|Parks and Recreation|4:07:01|the nativity scene in the park|Said the nativity scene in the park could not go up this year because of damage and a change of ownership.',
'Jeanne Hess|Government Operations|4:07:30|National black men in leadership award|Congratulated City Manager Hankins on a 2026 leadership award.',
'David Anderson|Immigration|4:08:42|to the burn grant that we accepted|Spoke at length about the Byrne grant: outrage and discernment, the history of accepting such grants, the legal review, the City Manager\'s safeguards, and said the City will not change its relationship with ICE.',
'David Anderson|Homelessness|4:18:38|To set aside $500,000 for winter sheltering|Said grant funds give room in the general fund, such as $500,000 for winter sheltering.',
])
