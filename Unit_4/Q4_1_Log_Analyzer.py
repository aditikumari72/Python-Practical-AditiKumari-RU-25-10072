# Name: Aditi Kumari
# Roll Number: RU-25-10072
# Unit: 4
# Question Number: 4.1
# Program: Multi-File Log Analyzer & Report Generator

from pathlib import Path
from datetime import datetime,timedelta
from collections import Counter
import re
base=Path(__file__).resolve().parent
messages=[('INFO','Server request completed'),('WARNING','Server memory usage high'),('ERROR','Database connection failed'),('INFO','Database connection restored'),('INFO','User login completed')]
with (base/'server.log').open('w',encoding='utf-8') as f:
    for i in range(25):
        level,msg=messages[i%len(messages)]
        f.write(f'{datetime(2026,12,1,9)+timedelta(minutes=i):%Y-%m-%d %H:%M:%S} {level} {msg}\n')
with (base/'server.log').open(encoding='utf-8') as f: text=f.read()
lines=text.splitlines(); severity=Counter(line.split()[2] for line in lines)
words=Counter(re.findall(r'[A-Za-z]+',text.lower()))
report=f'LOG ANALYSIS REPORT\nLines: {len(lines)}\nWords: {len(text.split())}\nCharacters: {len(text)}\n'+ '\n'.join(f'{s}: {severity[s]}' for s in ['INFO','WARNING','ERROR'])+'\nTop 5 words (alphabetic tokens):\n'+'\n'.join(f'{w}: {n}' for w,n in words.most_common(5))
with (base/'report.txt').open('w',encoding='utf-8') as f: f.write(report+'\n')
with (base/'audit.txt').open('a',encoding='utf-8') as f: f.write(datetime.now().isoformat()+' Analysis completed\n')
print(report)
