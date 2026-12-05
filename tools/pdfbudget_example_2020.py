"""Example config for tools/pdfbudget_build.py: the 2020 Adopted Budget (built Dec 4, 2026). Copy it for another year and change every part."""
NAME = 'City of Kalamazoo 2020 Adopted Budget'
URL = 'https://www.kalamazoocity.org/files/assets/public/financial-documents/budget/2020-adopted-budget-final.pdf'
TXT = '/home/claude/w/b2020/txt'
OUT = '/home/claude/w/b2020/out'
S = [
 ('01', 'cover-and-title-pages', 'Cover and title pages', 1, 3),
 ('02', 'table-of-contents', 'Table of contents', 4, 5),
 ('03', 'city-elected-officials-and-administration', 'City elected officials and administration', 6, 6),
 ('04', 'city-organizational-chart', 'City organizational chart', 7, 8),
 ('05', 'city-managers-transmittal', "City Manager's transmittal", 9, 14),
 ('06', 'budget-policies', 'Budget policies', 15, 26),
 ('07', 'budget-calendar', 'Budget calendar', 27, 28),
 ('08', 'community-profile', 'Community profile', 29, 34),
 ('09', 'budget-overview', 'Budget overview', 35, 43),
 ('10', 'summary-of-expenditures-all-funds', 'Summary of expenditures, all funds', 44, 44),
 ('11', 'revenues-and-expenditures-by-category', 'Summary of revenues and expenditures by category, by all fund types', 45, 46),
 ('12', 'projected-fund-balance-all-funds', 'Projected fund balance, all funds', 47, 49),
 ('13', 'position-comparison', 'Position comparison', 50, 58),
 ('14', 'taxable-values-and-levy-projections', 'Taxable values and levy projections', 59, 59),
 ('15', 'debt-service-schedule', 'Debt service schedule', 60, 60),
 ('16', 'general-fund-five-year-plan', 'General Fund operating budget summary and five-year fiscal plan', 61, 61),
 ('17', 'major-streets-five-year-plan', 'Major Streets budget summary and five-year fiscal plan', 62, 62),
 ('18', 'local-streets-five-year-plan', 'Local Streets budget summary and five-year fiscal plan', 63, 63),
 ('19', 'capital-improvement-program-five-year-plan', 'Capital Improvement Program and five-year fiscal plan', 64, 64),
 ('20', 'general-fund', 'General Fund', 65, 69),
 ('21', 'special-revenue-funds', 'Special revenue funds', 70, 72),
 ('22', 'special-revenue-grants-and-donations-funds', 'Special revenue grants and donations funds', 73, 75),
 ('23', 'enterprise-funds', 'Enterprise funds', 76, 76),
 ('24', 'pension-administration', 'Pension administration', 77, 77),
 ('25', 'opeb-trust-fund', 'OPEB trust fund', 78, 78),
 ('26', 'internal-service-funds', 'Internal service funds', 79, 80),
 ('27', 'city-administration', 'City Administration', 81, 81),
 ('28', 'city-attorney', 'City Attorney', 82, 82),
 ('29', 'city-clerk', 'City Clerk', 83, 83),
 ('30', 'internal-auditor', 'Internal Auditor', 84, 84),
 ('31', '311-customer-service', '311 Customer Service', 85, 85),
 ('32', 'human-resources', 'Human Resources', 86, 86),
 ('33', 'information-technology', 'Information Technology', 87, 87),
 ('34', 'management-services', 'Management Services Department', 88, 88),
 ('35', 'public-safety', 'Public Safety Department', 89, 89),
 ('36', 'public-services', 'Public Services Department', 90, 97),
 ('37', 'community-planning-and-economic-development', 'Community Planning and Economic Development', 98, 98),
 ('38', 'parks-and-recreation', 'Parks and Recreation Department', 99, 100),
 ('39', 'capital-improvement-program-capital-summaries', 'Capital Improvement Program budget and funding summaries', 101, 103),
 ('40', 'major-streets-capital-summaries', 'Major Streets capital budget and funding summaries', 104, 106),
 ('41', 'local-streets-capital-summaries', 'Local Streets capital budget and funding summaries', 107, 109),
 ('42', 'wastewater-capital-summaries', 'Wastewater capital budget and funding summaries', 110, 112),
 ('43', 'water-capital-summaries', 'Water capital budget and funding summaries', 113, 116),
 ('44', 'acronyms', 'Acronyms', 117, 118),
 ('45', 'glossary', 'Glossary', 119, 122),
]
GROUP = {**{k: 'Front matter' for k in ('01', '02', '03', '04')}, **{k: "City Manager's transmittal" for k in ('05', '06', '07', '08')},
         **{k: 'Budget summary' for k in [f'{i:02d}' for i in range(9, 20)]}, **{k: 'Budget by fund' for k in [f'{i:02d}' for i in range(20, 27)]},
         **{k: 'Budget by department' for k in [f'{i:02d}' for i in range(27, 39)]}, **{k: 'Five year capital summaries' for k in [f'{i:02d}' for i in range(39, 44)]},
         '44': 'Appendix', '45': 'Appendix'}
C = 'checked against the page image on 2026-12-04'
P = [
 (1, 'cover', 'cover picture', f'Cover (the whole page is made of pictures; {C}). A blue-tinted photo of a crowd at night under strings of small lights and large lighted globe-shaped ornaments, with the City of Kalamazoo logo ("THE CITY OF" over a large K and "Kalamazoo" in script) in white at the top left, and in large white letters at the bottom right: "2020 City of Kalamazoo Adopted Budget" (these words are also in the PDF text). No people are named.'),
 (6, '1', 'photo', f'Group photo ({C}): seven people in business clothes in a wood-paneled room, four standing behind three seated. The caption under it (in the page text) names them from left to right: Commissioner Chris Praedel, Commissioner Jack Urban, Commissioner Erin Knott, Commissioner Jeanne Hess, Vice Mayor Patrese Griffin, Mayor David Anderson, Commissioner Eric Cunningham. Heading above: "City of Kalamazoo, 53rd City Commission".'),
 (7, 'org chart', 'diagram (drawn in the PDF; names are in the page text, the boxes and lines are typed here)', f'Organization chart ({C}). Title: City of Kalamazoo, 2020 Organizational Chart; "Updated: Nov 2019" at the lower left. Top: Citizens of Kalamazoo. City Commission row (in a blue band): Commissioner Chris Praedel; Commissioner Jeanne Hess; Vice Mayor Patrese Griffin; Mayor David Anderson; Commissioner Erin Knott; Commissioner Eric Cunningham; Commissioner Jack Urban. A dashed line from the Commission leads to "Boards, Commissions & Committees" (dashed box). Under the Commission: City Attorney Clyde J. Robinson; City Manager James K. Ritsema; City Clerk Scott Borling; Internal Auditor Ann Videtich. Under the City Manager, three Deputy City Managers: Jeff Chamberlain (over Parks & Rec Director Sean Fletcher and Public Services Director James Baker); Laura Lam (over Chief Information Officer Tim Dubois and CPED Director Rebekah Kik); Patsy Moore (over HR/Labor Relations Dir. Shelly Dusek, Public Safety Chief Karianne Thomas, and Management Services Director/CFO Steve Vicenzi). A dashed box "City Assessor, Aaron Powers" is joined by a dashed line to the Management Services Director/CFO box.'),
 (9, '1', 'logo', f'City of Kalamazoo logo at the top left of the City Manager\'s letterhead ({C}); the letterhead text beside it is in the page text.'),
 (10, '1', 'diagram', f'Diagram (typed in from the picture; {C}): "Vision Alignment 10 : 5 : 1". A vertical bar on the left reads "Priority Based Budgeting" and one on the right "Public Participation Plan*". Ten Year Visions: City Strategic Vision; City Master Plan. Five Year Plans: Land Use/Zoning*; NMP*; Fiscal Plan; HUD; CIP; Parks & Rec.; TIP. One Year Actions: City Commission Strategic Calendar; Boards & Commisions Calendar ("Commisions" as printed); Annual Budget; Operational Plans; Departmental Work Plans. Footnote: "*Plans are reviewed every five years for accomplishment & relevance. If deemed necessary, an update process would be used to adjust the plans." (The same diagram text as in the 2021 Adopted Budget.)'),
]
for p in (8, 14, 28, 80, 100):
    P.append((p, '1', 'logo', f'Section divider page: the City of Kalamazoo logo ("THE CITY OF" over a large gray K and "Kalamazoo" in script), alone on the page ({C}). The same picture file is used on PDF pages 8, 14, 28, 80 and 100.'))
CH = [
 (35, 'chart 1', 'Pie chart "2020 Budget Total Expenditures, Percentage by Fund Type" (drawn in the PDF; labels from the page text, {C}): General 33%; Capital Improvement 6%; Special Revenue 11%; Grants and Donations 6%; Enterprise 44% (slices matched to the legend by color). Check: the 2020 expenditures on the Projected Fund Balance page (PDF page 48) give 33.3%, 6.0%, 11.3%, 5.8% and 43.5%.'),
 (36, 'chart 2', 'Pie chart "2020 General Fund Revenue, Percentage by Type" (drawn in the PDF; {C}): Taxes 31.5%; Intergovernmental 20.9%; Foundation for Excellence 24.7%; Charges for Services 16.2%; Other 5.2%; Transfers In 1.5%. Check against the General Fund page (PDF page 65), 2020 Budget: taxes 21,309,082; intergovernmental (state shared, fire reimbursement, other) 14,109,666; FFE 16,711,300; charges 10,934,812; other 3,546,580; transfers 1,000,000; of 67,611,440 these are 31.5%, 20.9%, 24.7%, 16.2%, 5.2% and 1.5%.'),
 (36, 'chart 3', 'Line chart "General Operating Property Tax Revenue, Millions$ (2011-2020), Includes Tax Capture" (drawn in the PDF; {C}): 2011 31.73; 2012 29.92; 2013 29.45; 2014 29.41; 2015 30.01; 2016 28.83; 2017 18.10; 2018 18.66; 2019 (Est) 19.25; 2020 (Proposed) 19.75. The large drop is between 2016 and 2017. Check: 2019 and 2020 match the tax levy page (PDF page 59): net operating revenue plus captured TIF, 19,252,034 and 19,748,390.'),
 (37, 'chart 4', 'Line chart "State Revenue Sharing, Million $s (2011-2020)" (drawn in the PDF; {C}): 2011 $8.06; 2012 $7.94; 2013 $8.25; 2014 $8.48; 2015 $8.51; 2016 $8.51; 2017 $9.05; 2018 $9.21; 2019 (Est) $9.44; 2020 (Proposed) $9.57. Check: 2018, 2019 and 2020 match State Shared Revenue on the General Fund page (9,208,199; 9,437,873; 9,565,666).'),
 (39, 'chart 5', 'Pie chart "2020 General Fund Budget By Department, Percentage of General Fund Expenditures" (drawn in the PDF; {C}): Public Safety 48%; Public Services 8%; Community Planning & Development 5%; Parks & Recreation 4%; Governance 19%; Other 2%; OPEB 9%; Transfers 5% (slices matched to the legend by color). Check against the General Fund pages (total 67,603,465): Public Safety 48.0%, Public Services 7.7%, CPED 4.6%, Parks 3.7%, governance departments (City Commission through Management Services) 19.1%, Other 2.6%, OPEB 9.3%, Transfers 5.0%; the printed labels are rounded so they add to 100% (Other shows 2%).'),
 (39, 'chart 6', 'Pie chart "2020 General Fund Budget By Expenditure Type, Percentage of General Fund Expenditures" (drawn in the PDF; {C}): Personnel 64%; Operating 23%; Capital 2%; Debt Service 6%; Transfers 5%. Check against the General Fund column of the 2020 category table (PDF page 46): 43,363,650; 15,752,465; 1,300,000; 3,834,850; 3,352,500 of 67,603,465 are 64.1%, 23.3%, 1.9%, 5.7% and 5.0%.'),
 (40, 'chart 7', 'Line chart "2020 General Fund Budget, Five Year Fiscal Plan: General Fund Projections: Revenues and Expenses" (drawn in the PDF; {C}): two lines, Total Revenue (blue) and Total Expenditures (red), from 2018 Actual through 2019 Projected, 2020 Budget and 2021 to 2025 Projected, on a scale of 60,000,000 to 80,000,000. No amounts are printed; the lines follow the five-year plan (PDF page 61): revenue 64.3 to 74.9 million and expenditures 64.8 to 74.7 million, crossing several times.'),
 (41, 'chart 8', 'Line chart "2020 General Fund Budget, Five Year Fiscal Plan: General Fund Projections: Fund Balance to Target" (drawn in the PDF; {C}): Target Unreserved Fund Balance (blue) and Unreserved Fund Balance (red), 2018 Actual to 2025 Projected, on a scale of 8,500,000 to 12,500,000. No amounts are printed; the lines follow the five-year plan (PDF page 61): the fund balance runs 11.26 million (2018) to 12.04 million (2021) to 11.22 million (2025), the target 9.12 million to 11.21 million, meeting in 2025.'),
 (41, 'chart 9', 'Pie chart "2020 Positions, Department Totals: Full Time Positions" (drawn in the PDF; {C}): Public Safety 278; Public Services 221; Community Planning & Development 41; Parks & Recreation 16; Governance 90. These add to 646, the full-time total on the Position Comparison pages (Governance = City Administration 14, City Attorney 7, City Clerk 6, Internal Auditor 1, 311 Customer Service 9, Human Resources 6, Information Technology 15, Management Services 32).'),
 (42, 'chart 10', 'Pie chart "2020 Capital Improvement Program: Total Capital Improvement, in millions" (drawn in the PDF; {C}): General CIP $8.3; Major Streets $5.3; Local Streets $1.2; Wastewater $10.5; Water $27.6 (slices matched to the legend by color); together $52.9, the total in the text above. The capital pages give 2020 Water projects of 28,609,500 ($28.6 million, also in the text on PDF page 43); see "Possible record issues" in info.txt.'),
 (42, 'chart 11', 'Pie chart "2020 Capital Financing by Source: Percentage by Funding Source" (drawn in the PDF; {C}): Bond 81.2%; Intergovernmental 11.0%; FFE Funded 4.7%; Other 3.1%. These percentages match a total of $52.9 million (see chart 10); with the capital pages\' total of 53,859,500 the shares are 81.5%, 10.8%, 4.6% and 3.1%.'),
]
for p, n, d in CH: P.append((p, n, 'chart (drawn in the PDF)', d.format(C=C)))
def printed(i): return i - 3 if i >= 9 else None
def fix(i, t):
    if i == 65:
        k = [n for n, l in enumerate(t) if '13,228,804' in l][0]
        assert t[k - 1].strip().startswith('Other Revenue')
        vals = t[k].replace('13,228,804', ' ' * len('13,228,804'))
        t[k - 1] = t[k - 1] + vals[len(t[k - 1]):]
        del t[k]
        t.insert(k, '[Note: the PDF text layer also holds the number 13,228,804 in the 2018 column of the line above, hidden under the visible "329,657"; it does not show on the page and is left out here. 13,228,804 is the 2018 Intergovernmental Contributions amount on PDF page 45.]')
    return t
