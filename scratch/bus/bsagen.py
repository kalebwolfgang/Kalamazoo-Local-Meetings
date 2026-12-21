"""Write typed-in text for BS&A property record pages (scanned, column order scrambled by the software)."""
import subprocess,sys
NOTE1='[scanned page: a printout of the BS&A online property record; the software text mixed up the columns, so the page was typed in by hand from the page image on 2026-12-20; {x}]'
LAND='''Land Division Act Information
Date of Last Split/Combine No Data to Display    Number of Splits Left Not Available
Date Form Filed No Data to Display    Unallocated Div.s of Parent Not Available
Date Created 01/01/0001    Unallocated Div.s Transferred Not Available
Acreage of Parent 0.00    Rights Were Transferred Yes
Split Number 0    Courtesy Split No
Parent Parcel No Data to Display'''
DISC='''**Disclaimer: BS&A Software provides BS&A Online as a way for municipalities to display information online and is not responsible for the content or accuracy of the data herein. This data is provided for reference only and WITHOUT WARRANTY of any kind, expressed or inferred. Please contact your local municipality if you believe there are errors in the data.

Copyright © 2023 BS&A Software, Inc.'''
def summary(p,v):
    t=NOTE1.format(x=v['note'])+f'''

AccessMyGov.com is now bsaonline.com. Please change your bookmarks and website links.
{v['addr']} (Property Address)
Parcel Number: {v['parcel']} Customer ID: {v['cust']}
[photo: {v['photo']}] Property Owner: {v['owner']}
Summary Information
> Assessed Value: {v['av']} | Taxable Value: {v['tv']}    > Property Tax information found
> {v['bd']} Building Department records found    > {v['inv']} Invoices Found, Amount Due: 0.00
Item 1 of {v['items']}    {v['images']}
Parcel is Vacant

Owner and Taxpayer Information
Owner: {v['own2']}
Taxpayer: {v['own2']}

General Information for Tax Year 2023
Property Class 402 RESIDENTIAL-VACANT    Unit 00 City of Kalamazoo
School District KALAMAZOO CITY SCHOOL DIST    Assessed Value {v['av']}
Old Parcel # {v['old']}    Taxable Value {v['tv']}
District 0    State Equalized Value {v['tv']}
ASR PRE Changes No Data to Display    Date of Last Name Change {v['namechg']}
R-Fclose;P-Use No Data to Display    Notes Not Available
Historical District No    Census Block Group No Data to Display
Vet or Pov Ex No Data to Display    Exemption No Data to Display

Principal Residence Exemption Information
Homestead Date {v['home']}
Principal Residence Exemption | June 1st | Final
2023 | 0.0000 % | 0.0000 %

Previous Year Information
Year | MBOR Assessed | Final SEV | Final Taxable
{v['prev']}

Land Information
Zoning Code {v['zone']}    Total Acres {v['acres']}
Land Value $0    Land Improvements $0
Renaissance Zone No    Renaissance Zone Expiration Date No Data to Display
ECF Neighborhood {v['ecf']}    Mortgage Code No Data to Display
Lot Dimensions/Comments No Data to Display    Neighborhood Enterprise Zone No

Privacy - Terms'''
    return t
def detail(p,v):
    t=NOTE1.format(x=v['note'])+f'''

Lot(s) | Frontage | Depth
{v['lots']}

Legal Description
{v['legal']}

{LAND}

Sale History
Sale Date | Sale Price | Instrument | Grantor | Grantee | Terms of Sale | Liber/Page | Comments
{v['sales']}

{DISC}'''
    return t
PREV0='\n'.join(f'{y} | $0 | $0 | $0' for y in range(2022,2017,-1))
def put(p,text):
    open(f'/tmp/bsa{p}.txt','w').write(text)
    subprocess.run(['python3','setpage.py','out/packet',str(p),f'/tmp/bsa{p}.txt'],check=True)
