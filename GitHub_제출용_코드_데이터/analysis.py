# -*- coding: utf-8 -*-
"""Reproduce report figures and derived tables from submitted CSVs."""
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager
ROOT=Path(__file__).resolve().parent
W=ROOT/'output'; W.mkdir(exist_ok=True)
def load(name): return pd.read_csv(ROOT/'data'/name, encoding='utf-8-sig')
annual=load('annual_july.csv')
assert not annual.duplicated(['game','year']).any()
names=annual.game.drop_duplicates().tolist()
A=annual.pivot(index='game',columns='year',values='share_pct').loc[names].to_numpy()
assert A.shape==(7,7) and np.isfinite(A).all()
month_df=pd.concat([load('historical_monthly.csv'),load('recent_monthly.csv')],ignore_index=True)
assert not month_df.duplicated(['game','month']).any()
monthly=month_df.set_index(['game','month']).share_pct
event_df=load('update_events.csv'); sales_df=load('sales.csv')
fonts={f.name for f in font_manager.fontManager.ttflist}
font=next((f for f in ['NanumGothic','Malgun Gothic','AppleGothic','Noto Sans CJK KR'] if f in fonts),'DejaVu Sans')
if font=='DejaVu Sans': print('Warning: install a Korean font for chart labels.')
plt.rcParams.update({'font.family':font,'axes.unicode_minus':False,'font.size':10,'axes.spines.top':False,'axes.spines.right':False,'figure.dpi':180}); blue='#285477'; orange='#b95c35'; gray='#8998a3'; teal='#347c7b'; years=np.arange(2016,2023)
def save(fig,n): fig.tight_layout(); fig.savefig(W/f'{n}.png',bbox_inches='tight',facecolor='white');plt.close(fig)
def chart(n,fig): save(fig,n)
cv=A.std(axis=1)/A.mean(axis=1)*100
fig,ax=plt.subplots(figsize=(7.1,2.7)); ix=np.argsort(cv); ax.barh([names[i] for i in ix],cv[ix],color=[orange if i==6 else blue for i in ix]); ax.set_xlabel('변동계수 (%)');ax.set_xlim(0,61);ax.grid(axis='x',alpha=.22); ax.set_axisbelow(True)
for j,i in enumerate(ix):ax.text(cv[i]+.7,j,f'{cv[i]:.1f}%',va='center',fontsize=9)
chart('cv',fig)
cases=[]
for i,a in enumerate(A):
 for j in range(1,len(a)-2):
  if a[j]/a[j-1]-1>=.5:cases.append((names[i],int(years[j]),a[j-1],a[j],a[j+1],a[j+2]))
fig,ax=plt.subplots(figsize=(7.1,3));
for k,(name,y,prev,cur,one,two) in enumerate(cases):
 vals=[100,one/cur*100,two/cur*100]; ax.plot([0,1,2],vals,'o-',lw=2.2,label=f'{name} {y}',color=[blue,teal,gray,orange][k]);ax.text(2.04,vals[-1],f'{vals[-1]:.0f}',va='center',fontsize=9)
ax.axhline(100,ls='--',color='#777',lw=1);ax.set_xticks([0,1,2],['급등년','1년 뒤','2년 뒤']);ax.set_ylabel('지속 지수 (급등년=100)');ax.set_xlim(-.12,2.27);ax.grid(axis='y',alpha=.2);ax.legend(ncol=2,loc='upper left',fontsize=9);chart('survive',fig)
fig,ax=plt.subplots(figsize=(7.1,2.65));a=A[6];ax.plot(years,a,'o-',lw=2.5,color=orange);ax.set_ylim(0,1.95);ax.set_ylabel('PC방 점유율 (%)');ax.set_xticks(years);ax.grid(axis='y',alpha=.22)
for y,v in zip(years,a):ax.annotate(f'{v:.2f}',(y,v),xytext=(0,8),textcoords='offset points',ha='center',fontsize=9)
chart('kartyear',fig)
fig,ax=plt.subplots(figsize=(7.1,2.75)); m=['18.11','18.12','19.01','19.02','19.03']; vals=[monthly.loc[('카트라이더','20'+v.replace('.','-'))] for v in m];ax.plot(m,vals,'o-',color=orange,lw=2.5);ax.axvspan(.65,1.35,color=orange,alpha=.1);ax.set_ylim(0,5.2);ax.set_ylabel('PC방 점유율 (%)');ax.grid(axis='y',alpha=.2)
for j,v in enumerate(vals):ax.text(j,v+.17,f'{v:.2f}',ha='center')
chart('kartmonth',fig)
events=[]
for row in event_df.itertuples(index=False):
 p=pd.Period(row.event_month, freq="M")
 a,b,c=[monthly.loc[(row.game,str(p+i))] for i in (-1,0,1)]
 events.append((row.label,a,b,c))
def rate(a,b):return (b/a-1)*100
fig,ax=plt.subplots(figsize=(7.1,3.25));y=np.arange(len(events));r1=[rate(a,b) for _,a,b,c in events];r2=[rate(b,c) for _,a,b,c in events];ax.barh(y-.17,r1,.32,color=blue,label='당월 / 전월');ax.barh(y+.17,r2,.32,color=orange,label='익월 / 당월');ax.set_yticks(y,[v[0] for v in events]);ax.invert_yaxis();ax.axvline(0,color='#777',lw=.8);ax.set_xlim(-32,330);ax.set_xlabel('점유율 상대 증감률 (%)');ax.legend(loc='upper right',fontsize=9);ax.grid(axis='x',alpha=.2);ax.set_axisbelow(True)
for j,vs in enumerate(zip(r1,r2)):
 for off,v in zip([-.17,.17],vs):ax.text(v+4 if v>=0 else v-3,j+off,f'{v:+.1f}',ha='left' if v>=0 else 'right',va='center',fontsize=8)
chart('updates',fig)
fig,ax=plt.subplots(figsize=(7.1,2.6)); x=np.arange(2); share=((sales_df.share_2025_pct/sales_df.share_2024_pct-1)*100).tolist(); usage=((sales_df.share_2025_pct/sales_df.share_2024_pct*sales_df.market_time_ratio-1)*100).tolist(); sales=sales_df.sales_growth_pct.tolist();
for j,(v,l,c) in enumerate(zip([share,usage,sales],['점유율 증가율','추정 이용시간 증가율','매출 증가율'],[blue,teal,orange])):
 bars=ax.bar(x+(j-1)*.23,v,.21,label=l,color=c);ax.bar_label(bars,fmt='%.1f%%',padding=3,fontsize=9)
ax.set_xticks(x,['메이플스토리','던전앤파이터']);ax.set_ylim(0,170);ax.set_ylabel('전년 대비 증가율 (%)');ax.legend(ncol=3,fontsize=8,loc='upper left');ax.grid(axis='y',alpha=.2);ax.set_axisbelow(True);chart('sales',fig)

# Export the calculated values (not manually entered results).
pd.DataFrame({'game':names,'mean_share_pct':A.mean(axis=1),'std_population_pp':A.std(axis=1),'cv_pct':cv}).to_csv(W/'descriptive_stats.csv',index=False,encoding='utf-8-sig')
pd.DataFrame([(n,y,a,b,rate(a,b),c/b*100,e/b*100) for n,y,a,b,c,e in cases],columns=['game','surge_year','prior_share_pct','surge_share_pct','surge_growth_pct','year1_index','year2_index']).to_csv(W/'surge_results.csv',index=False,encoding='utf-8-sig')
pd.DataFrame([(n,a,b,c,rate(a,b),rate(b,c),c/b*100) for n,a,b,c in events],columns=['event','prior_share_pct','event_share_pct','next_share_pct','event_growth_pct','next_growth_pct','next_index']).to_csv(W/'update_results.csv',index=False,encoding='utf-8-sig')
sales_df.assign(share_growth_pct=share,estimated_usage_growth_pct=usage).to_csv(W/'sales_results.csv',index=False,encoding='utf-8-sig')
print('Created 6 charts and 4 calculated CSV files in', W)
