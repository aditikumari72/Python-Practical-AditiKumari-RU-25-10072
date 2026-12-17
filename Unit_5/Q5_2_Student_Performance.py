# Name: Aditi Kumari
# Roll Number: RU-25-10072
# Unit: 5
# Question Number: 5.2
# Program: Multi-Chart Student Performance Report

import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from pathlib import Path
import random
base=Path(__file__).resolve().parent
rng=random.Random(42)
subjects=['Python','Math','English','Physics','DSA']
rows=[]
for i in range(25):
    ability=35+i*2.5
    rows.append([f'S{i+1:02}']+[max(0,min(100,round(ability+rng.randint(-12,12)))) for s in subjects])
df=pd.DataFrame(rows,columns=['Student']+subjects)
df['Total']=df[subjects].sum(axis=1); df['Percentage']=df.Total/5
def grade(p): return 'A' if p>=80 else 'B' if p>=70 else 'C' if p>=60 else 'D' if p>=40 else 'F'
df['Grade']=df.Percentage.map(grade); df.to_csv(base/'student_data.csv',index=False)
avg=df[subjects].mean(); print(avg); print(df)
def save(fig,name):
    fig.tight_layout(); fig.savefig(base/name,dpi=300); plt.close(fig)
fig,ax=plt.subplots(figsize=(8,5)); bars=ax.bar(subjects,avg,label='Average marks'); ax.bar_label(bars,fmt='%.1f'); ax.set(title='Average marks by subject',ylabel='Marks / 100',ylim=(0,100)); ax.grid(axis='y',alpha=.25); ax.legend(); save(fig,'subject_averages.png')
counts=df.Grade.value_counts().sort_index(); explode=[.1 if g==counts.idxmax() else 0 for g in counts.index]
fig,ax=plt.subplots(figsize=(7,5)); wedges,*_=ax.pie(counts,labels=counts.index,autopct='%1.1f%%',explode=explode,startangle=90); ax.set_title('Grade distribution'); ax.legend(wedges,counts.index,title='Grade',loc='upper right'); save(fig,'grade_distribution.png')
fig,ax=plt.subplots(figsize=(8,5)); ax.hist(df.Percentage,bins=range(0,101,10),edgecolor='black',label='Students'); ax.set(title='Overall percentage distribution',xlabel='Percentage',ylabel='Students'); ax.grid(axis='y',alpha=.25); ax.legend(); save(fig,'percentage_histogram.png')
