# Name: Aditi Kumari
# Roll Number: RU-25-10072
# Unit: 4
# Question Number: 4.2
# Program: Structured Data ETL Pipeline

import csv,json,statistics,html
import xml.etree.ElementTree as ET
from pathlib import Path
from collections import Counter
base=Path(__file__).resolve().parent
fields=['ID','Name','Branch','Score','Status']
names=['Ananya','Rohan','Meera','Kabir','Diya','Arjun','Isha','Neha','Vivek','Tara','Aman','Sana']
scores=[85,72,91,48,67,55,78,39,88,64,59,95]
with (base/'students.csv').open('w',newline='',encoding='utf-8') as f:
    w=csv.writer(f); w.writerow(fields)
    for i,(name,score) in enumerate(zip(names,scores)): w.writerow([i+1,name,['CSE','IT','ECE'][i%3],score,'Pass' if score>=40 else 'Fail'])
with (base/'students.csv').open(encoding='utf-8') as f: rows=list(csv.DictReader(f))
for row in rows: row['Score']=int(row['Score']); row['ID']=int(row['ID'])
values=[r['Score'] for r in rows]; summary={'mean':statistics.mean(values),'min':min(values),'max':max(values),'count_per_branch':dict(Counter(r['Branch'] for r in rows))}
clean=[r for r in rows if r['Score']>=60]
(base/'cleaned_data.json').write_text(json.dumps(clean,indent=2),encoding='utf-8')
root=ET.Element('Students')
for row in clean:
    node=ET.SubElement(root,'Student')
    for k,v in row.items(): ET.SubElement(node,k).text=str(v)
ET.indent(root); ET.ElementTree(root).write(base/'cleaned_data.xml',encoding='utf-8',xml_declaration=True)
header=''.join(f'<th>{k}</th>' for k in fields)
body=''.join('<tr>'+''.join(f'<td>{html.escape(str(r[k]))}</td>' for k in fields)+'</tr>' for r in clean)
(base/'report.html').write_text(f'<!doctype html><html><meta charset="utf-8"><title>Student ETL</title><style>body{{font-family:Arial;margin:40px}}table{{border-collapse:collapse}}td,th{{padding:12px;border:1px solid #aaa}}th{{background:#234;color:white}}</style><h1>Students scoring at least 60</h1><p>{html.escape(str(summary))}</p><table><tr>{header}</tr>{body}</table></html>',encoding='utf-8')
print(summary,'Filtered records:',len(clean))
