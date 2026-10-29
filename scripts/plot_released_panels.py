#!/usr/bin/env python3
"""Inspect the released mean neutral-distance effects without recomputing models."""
from pathlib import Path
import argparse
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
ROOT=Path(__file__).resolve().parents[1]
def main():
 ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--output',type=Path,default=Path('outputs/inspection'));a=ap.parse_args();a.output.mkdir(parents=True,exist_ok=True)
 p=ROOT/'source_data/main_figures/Fig2/fig2a_neutral_distance.csv'
 if not p.exists():p=p.with_suffix('.csv.gz')
 d=pd.read_csv(p);order=['ENA','CSA','NAWA','ESEA','SSA','LAC','OCE'];models=['gpt52','claude_sonnet46','gemini25flash'];labels=['GPT-5.2','Claude Sonnet 4.6','Gemini 2.5 Flash'];colors=['#4D80BC','#76789B','#C9758E']
 fig,axes=plt.subplots(1,3,figsize=(9,3.5),sharey=True,layout='constrained')
 for ax,model,label,color in zip(axes,models,labels,colors):
  g=d[d.model_key==model].set_index('region_abbr').loc[order];v=g.mean_pair_distance
  ax.errorbar(v,range(len(g)),xerr=[v-g.ci95_low,g.ci95_high-v],fmt='o',color=color,capsize=2,markersize=4)
  ax.set_title(label);ax.set_xlabel('Mean cosine distance to neutral');ax.set_yticks(range(7),order);ax.grid(axis='x',alpha=.18);ax.spines[['top','right']].set_visible(False)
 axes[0].invert_yaxis()
 for suffix in ['png','pdf']:fig.savefig(a.output/('neutral_distance_inspection.'+suffix),dpi=200)
 plt.close(fig);print(a.output.resolve())
if __name__=='__main__':main()
