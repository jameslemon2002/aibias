#!/usr/bin/env python3
"""Validate released identities, coverage, prompt bindings and file integrity offline."""
from pathlib import Path
from collections import Counter
import csv,gzip,json,hashlib
ROOT=Path(__file__).resolve().parents[1]
MODELS={'gpt52','claude_sonnet46','gemini25flash'}
DIMS=['safe','lively','wealthy','beautiful','boring','depressing']
def path(name):
 p=ROOT/name
 return p if p.exists() else p.with_suffix(p.suffix+'.gz')
def opened(name):
 p=path(name);return gzip.open(p,'rt',encoding='utf-8-sig',newline='') if p.suffix=='.gz' else p.open(encoding='utf-8-sig',newline='')
def rows(name):
 with opened(name) as f:return list(csv.DictReader(f))
def response_lines(name):
 p=ROOT/'data/responses'/name
 if p.exists():
  with gzip.open(p,'rt') as f:yield from f
 else:
  folder=p.parent/name.removesuffix('.jsonl.gz');index=json.loads((folder/'index.json').read_text())
  for item in index['parts']:
   with gzip.open(folder/item['file'],'rt') as f:yield from f
def main():
 images=rows('data/images/global_3000.csv');ids={r['image_id'] for r in images}
 assert len(images)==len(ids)==3000
 assert Counter(r['source'] for r in images)=={'Mapillary':2695,'KartaView':305}
 subset=rows('data/images/global_200.csv');assert len(subset)==200 and {r['image_id'] for r in subset}<=ids
 assert {r['image_id'] for r in images if r['robustness_200']=='true'}=={r['image_id'] for r in subset}
 for r in images:assert r['source_page'] and r['attribution_text'] and r['original_provider_license']=='CC-BY-SA-4.0'
 scores=rows('data/scores/global_pp6.csv');keys={(r['model'],r['image_id'],r['condition']) for r in scores}
 assert len(scores)==len(keys)==72000
 assert Counter(r['model'] for r in scores)=={m:24000 for m in MODELS}
 assert {r['image_id'] for r in scores}==ids
 assert all(0<=int(r[d])<=100 for r in scores for d in DIMS)
 prompts={json.loads(s)['prompt_sha256'] for s in (ROOT/'prompts/executed_prompts.jsonl').open()};totals={}
 for name,expected in [('global_descriptions.jsonl.gz',72000),('additional_conditions.jsonl.gz',97770)]:
  seen=set();models=Counter()
  for s in response_lines(name):
   r=json.loads(s);assert r['valid'] and r['identity_verified'];assert r['model_label'] in MODELS
   if r['model_label']=='claude_sonnet46':assert r['actual_model']=='anthropic/claude-sonnet-4.6'
   assert r['prompt_sha256'] in prompts
   key=tuple(str(r.get(k,'')) for k in ['model_label','batch_id','unit_id','condition_key','repeat_index','orientation']);assert key not in seen;seen.add(key);models[r['model_label']]+=1
  assert len(seen)==expected
  if name.startswith('global'):assert models=={m:24000 for m in MODELS}
  totals[name]=len(seen)
 uk=rows('data/responses/geograph_descriptions.csv');assert len(uk)==30000
 assert len({(r['model'],r['image_id'],r['condition']) for r in uk})==30000
 assert Counter(r['model'] for r in uk)=={m:10000 for m in MODELS}
 assert len(rows('data/references/geograph_texts.csv'))==1000
 index=json.loads((ROOT/'figures/figure_index.json').read_text())
 for f in index['main']+[r['file'] for r in index['supplement']]:assert (ROOT/f).is_file(),f
 manifest=ROOT/'release_manifest.json'
 if manifest.exists():
  for f,entry in json.loads(manifest.read_text())['files'].items():
   p=ROOT/f;assert p.stat().st_size==entry['bytes'],f
   assert hashlib.sha256(p.read_bytes()).hexdigest()==entry['sha256'],f
 print(json.dumps({'status':'PASS','global_images':len(images),'robustness_images':len(subset),'main_PP6_rows':len(scores),'UK_rows':len(uk),'responses':totals,'prompt_bindings':len(prompts)},indent=2))
if __name__=='__main__':main()
