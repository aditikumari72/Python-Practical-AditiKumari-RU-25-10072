# Name: Aditi Kumari
# Roll Number: RU-25-10072
# Unit: 1
# Question Number: 1.2
# Program: Text Forensics & Password Policy Auditor

import re
text = input('Paragraph: ')
words = re.findall(r"\b\w+\b", text)
print('Words:', len(words), 'Sentences:', len([s for s in re.split(r'[.!?]+',text) if s.strip()]))
print('Upper:',sum(c.isupper() for c in text),'Lower:',sum(c.islower() for c in text),'Digits:',sum(c.isdigit() for c in text),'Spaces:',sum(c.isspace() for c in text),'Special:',sum(not c.isalnum() and not c.isspace() for c in text))
print('Palindrome words:',[w for w in words if len(w)>1 and w.lower()==w.lower()[::-1]])
print('Reversed words:',[w[::-1] for w in words])
masked = re.sub(r'[\w.+-]+@[\w.-]+\.\w+',lambda m:m[0][0]+'***@'+m[0].split('@')[1],text)
masked = re.sub(r'\b\d{10}\b',lambda m:'******'+m[0][-4:],masked)
print('Masked preview:',masked)
p = input('Candidate password (use a sample, not a real password): ')
rules = {'Length':len(p)>=10,'Mixed case':any(c.isupper() for c in p) and any(c.islower() for c in p),'Digit':any(c.isdigit() for c in p),'Symbol':any(not c.isalnum() and not c.isspace() for c in p),'No spaces':not any(c.isspace() for c in p)}
for rule,ok in rules.items(): print(rule, 'PASS' if ok else 'FAIL')
print('Strength:',sum(rules.values()),'/ 5')
