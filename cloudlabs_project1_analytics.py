import numpy as np, matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt, os
SEED=5024; OUT=os.path.join(os.path.dirname(__file__),"chart_p1.png")
NAVY,TEAL,AMBER,RED,LGREY,SLATE="#1B3A5C","#00897B","#FF8F00","#C62828","#F5F5F5","#546E7A"
rng=np.random.default_rng(SEED); x=np.arange(24); ticks=x[::4]; tlabels=[f"M{i+1}" for i in range(0,24,4)]
systems=["Salesforce","Jenkins","Jira","Confluence","REST API"]; cols=[NAVY,TEAL,AMBER,RED,SLATE]
compl={s:np.clip(float(rng.uniform(83,97))+np.cumsum(rng.normal(0,0.3,24)),75,99.5) for s in systems}
etl=np.clip(89+np.cumsum(rng.normal(0,0.22,24)),80,99)
fi=np.clip(rng.integers(2,7,24).astype(float),1,10); fs=np.clip(rng.integers(1,5,24).astype(float),0,8); ft=np.clip(rng.integers(0,4,24).astype(float),0,6)
fig,(ax1,ax2)=plt.subplots(2,1,figsize=(11.5,4),dpi=150)
fig.patch.set_facecolor(LGREY);ax1.set_facecolor(LGREY);ax2.set_facecolor(LGREY)
[ax1.plot(x,compl[s],color=c,lw=1.8,label=s,alpha=0.9) for s,c in zip(systems,cols)]
ax1.axhline(95,color=RED,ls='--',lw=1,label="Target (95%)")
ax1.set_title("CloudLabs -- Systems Integration Data Completeness by Platform (24 Months)",fontsize=9,color=NAVY,fontweight='bold')
ax1.set_ylabel("Completeness (%)",fontsize=8);ax1.set_xticks(ticks);ax1.set_xticklabels(tlabels,fontsize=7)
ax1.legend(fontsize=7,loc='lower right',ncol=3);ax1.tick_params(labelsize=7)
ax2.plot(x,etl,color=TEAL,lw=2,label="Integration Success Rate (%)",zorder=3);ax2.fill_between(x,etl,80,alpha=0.1,color=TEAL)
ax2b=ax2.twinx()
ax2b.bar(x-0.4,fi,0.28,color=RED,alpha=0.7,label="API Failure");ax2b.bar(x-0.1,fs,0.28,color=AMBER,alpha=0.7,label="Schema Error");ax2b.bar(x+0.2,ft,0.28,color=SLATE,alpha=0.7,label="Timeout")
ax2.set_ylabel("Success Rate (%)",fontsize=8);ax2b.set_ylabel("Failures (count)",fontsize=8)
ax2.set_xticks(ticks);ax2.set_xticklabels(tlabels,fontsize=7)
ax2.legend(fontsize=7,loc='lower left');ax2b.legend(fontsize=7,loc='upper right',ncol=3)
ax2.tick_params(labelsize=7);ax2b.tick_params(labelsize=7);ax2.set_title("Systems Integration Success Rate and Failure Categories",fontsize=9,color=NAVY)
plt.tight_layout();plt.savefig(OUT,dpi=150,bbox_inches="tight");plt.close();print(f"Saved: {OUT}")
