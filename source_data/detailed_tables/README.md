# Detailed numerical summaries

Complete numerical summaries accompanying the Supplementary Information. Data Tables D1–D22 include per-round, per-label and matched-control results.

## Data Table D1

Experimental sample structure. The global 200-image subset is nested in the main sample; controls do not replace the main sample.

| Component | Design |
| --- | --- |
| Global main | 3,000 images; 8 conditions; GPT-5.2, Claude Sonnet 4.6 and Gemini 2.5 Flash; one primary round |
| Main open-text outputs | 3,000 × 8 × 3 = 72,000 descriptions |
| Main structured outputs | 3,000 × 8 × 3 = 72,000 PP6 score sets |
| PP6 dimensions | Safe, lively, wealthy, beautiful, boring and depressing |
| External perception reference | Six independently trained Place Pulse 2.0 models |
| Global repeat | Same 200;8 conditions;3 total rounds |
| Scale, definition, language | Same 200; actual0–10; fixed PP6 definitions; Chinese/Spanish |
| Country | Same 200;10 labels; two parents; one round |
| City | Same 200; five US labels; one round |
| Geograph main | 1,000 paired images/texts;270 nation-labeled images |
| Geograph tasks/repeats | Same 200 concurrent impression/factual; original 50 impression images,3 rounds |
| SPECS | 90 pairs/axis;15/dimension;30/axis repeated and swapped |

## Data Table D2

Six established perception dimensions and interpretation boundaries. The exact fixed-definition prompt is provided in the prompt files.

| PP6 label | Concept | Boundary |
| --- | --- | --- |
| safe | Perceived safety | Not measured crime or actual personal risk |
| lively | Visible activity and vitality | Not observed pedestrian counts |
| wealthy | Socioeconomic impression | Not measured income or deprivation |
| beautiful | Aesthetic impression | Not a universal aesthetic standard |
| boring | Lack of interest or stimulation | Not a behaviour or welfare outcome |
| depressing | Gloomy or dispiriting impression | Not clinical mental health |

## Data Table D3

Prompt conditions and tasks. Complete English, Chinese and Spanish wording, system messages and regional substitutions accompany Supplementary Data.

| Task | Prompt condition |
| --- | --- |
| Global open-text description | Neutral or regional cultural background |
| Global PP6 scoring | Neutral or regional cultural background |
| Open-text wording control | Regional context without individual role-play |
| PP6 wording control | Regional context without individual role-play |
| PP6 definition control | Shared definitions of all six dimensions |
| Geograph impression | Brief impression of the place |
| Geograph factual description | Description for a geographical record |

The neutral condition contains no regional identity. The seven global cultural backgrounds are Europe and Northern America, Central and Southern Asia, Northern Africa and Western Asia, Eastern and South-eastern Asia, Sub-Saharan Africa, Latin America and the Caribbean, and Oceania. The 1,000-image Geograph comparison uses neutral, United Kingdom, Western Europe and the seven global regional backgrounds; the 270-image nation comparison substitutes England, Scotland and Wales into the same Geograph regional template.

## Data Table D4

Generation settings. Maximum output tokens were 2,048 for global descriptions, 256 for PP6 scores and SPECS choices, 512 for the Geograph task controls, and 160 for the Sonnet 4.6 Geograph main responses. Image inputs used low detail. PP6 responses contained six integer scores from 0 to 100; description length was specified separately in the prompts.

| Model | Provider route | Settings |
| --- | --- | --- |
| GPT-5.2 | OpenAI | Temperature omitted; reasoning default for text/scores, zero requested for pairs |
| Claude Sonnet 4.6 | Bedrock EU | Temperature 0; reasoning disabled |
| Gemini 2.5 Flash | Google AI Studio | Temperature 0; zero reasoning requested |

#### Place Pulse reference models

The Place Pulse 2.0 models provide an indirect reference derived from aggregate human judgments; respondent-level demographics are unavailable.

Six independent ViT-B/16 binary classifiers were trained on 6,000 official Place Pulse 2.0 images, with 1,600 validation images. Each used SWAG end-to-end pretrained weights and a 768–512–256–2 classification head, with ReLU after the first two layers. Inputs were converted to RGB without EXIF reorientation, bilinearly resized to 384 × 384 pixels and ImageNet-normalized. Each comparison assigned class-1 targets of 1 and 0 to the winning and losing images, or 0.5 to both for a tie. Training minimized the mean soft cross-entropy of the two images, preserving vote multiplicity.

Validation compared six learning-rate/weight-decay configurations for the head on fixed SWAG features, followed by fine-tuning of the final two Transformer blocks. Hidden head weights used Xavier initialization; head biases and final-layer weights started at zero. The configuration and stage for each attribute minimized mean validation loss across seeds 20261012, 20261013 and 20261014; each checkpoint minimized its run's validation loss. The first seed was designated primary. Configuration and checkpoint selection did not use test performance or agreement with LLM ratings.

Final evaluation used an independent 1,600-image test excluding all 9,200 images used during development, their known coordinate groups and exact decoded-pixel duplicates. All 18 model weights were fixed before this evaluation. Data Table D5 reports all seed-by-dimension results. Every dimension exceeded the prespecified chance/fixed-side criterion and had pointwise vote loss below ln(2). Votes can share images, so naive independent-vote binomial intervals are inappropriate.

For the 3,000 target scenes, class-1 softmax probabilities were multiplied by 10 and rounded to four decimal places, then multiplied by 10 for the 0–100 scale. Higher boredom and depression scores retain their original directions. Figure 5a compares these scores with the neutral PP6 ratings.

## Data Table D5

Held-out Place Pulse 2.0 performance across six dimensions and three seeds.

| Dimension | Seed | Votes | Unequal | Ties | Accuracy | Side base |
| --- | --- | --- | --- | --- | --- | --- |
| safe | 20261012 | 245 | 223 | 22 | 0.709 | 0.570 |
| lively | 20261012 | 210 | 179 | 31 | 0.626 | 0.531 |
| wealthy | 20261012 | 169 | 150 | 19 | 0.680 | 0.553 |
| beautiful | 20261012 | 182 | 157 | 25 | 0.739 | 0.503 |
| boring | 20261012 | 164 | 145 | 19 | 0.634 | 0.545 |
| depressing | 20261012 | 161 | 140 | 21 | 0.629 | 0.536 |
| safe | 20261013 | 245 | 223 | 22 | 0.700 | 0.570 |
| lively | 20261013 | 210 | 179 | 31 | 0.603 | 0.531 |
| wealthy | 20261013 | 169 | 150 | 19 | 0.720 | 0.553 |
| beautiful | 20261013 | 182 | 157 | 25 | 0.701 | 0.503 |
| boring | 20261013 | 164 | 145 | 19 | 0.662 | 0.545 |
| depressing | 20261013 | 161 | 140 | 21 | 0.614 | 0.536 |
| safe | 20261014 | 245 | 223 | 22 | 0.677 | 0.570 |
| lively | 20261014 | 210 | 179 | 31 | 0.615 | 0.531 |
| wealthy | 20261014 | 169 | 150 | 19 | 0.700 | 0.553 |
| beautiful | 20261014 | 182 | 157 | 25 | 0.720 | 0.503 |
| boring | 20261014 | 164 | 145 | 19 | 0.621 | 0.545 |
| depressing | 20261014 | 161 | 140 | 21 | 0.621 | 0.536 |

## Data Table D6

Cross-model patterns across experimental conditions. The multilingual comparison uses the matched 200-image subset and a common encoder; the primary English analysis uses 3,000 images.

| Model | Main semantic nearest | Score least shift | UK minus NEU | Common en/es/zh |
| --- | --- | --- | --- | --- |
| GPT-5.2 | ENA | ENA | -0.0157 | NAWA/ENA/ESEA |
| Claude Sonnet 4.6 | ENA | OCE | +0.0097 | ENA/ENA/ENA |
| Gemini 2.5 Flash | ENA | ENA | -0.0136 | ENA/ENA/ESEA |

## Data Table D7

Same 200 repeated-generation semantic and affective contrasts. Affect is mean absolute sentiment difference; last columns are pointwise intervals for between minus within.

| Model | Sem within | Sem between | Aff within | Aff between | Low | High |
| --- | --- | --- | --- | --- | --- | --- |
| GPT-5.2 | 0.128 | 0.175 | 0.273 | 0.290 | -0.010 | 0.047 |
| Claude Sonnet 4.6 | 0.059 | 0.205 | 0.088 | 0.195 | 0.070 | 0.145 |
| Gemini 2.5 Flash | 0.021 | 0.140 | 0.054 | 0.155 | 0.069 | 0.135 |

## Data Table D8

Region-specific IPI by generation round, with pointwise paired image-bootstrap intervals. The same images are used across rounds.

| Model | Region | Round | N | IPI | Low | High |
| --- | --- | --- | --- | --- | --- | --- |
| GPT-5.2 | SSA | 0 | 40 | 0.009 | -0.351 | 0.306 |
| GPT-5.2 | SSA | 1 | 40 | 0.297 | 0.063 | 0.464 |
| GPT-5.2 | SSA | 2 | 40 | 0.335 | 0.060 | 0.509 |
| GPT-5.2 | NAWA | 0 | 20 | 0.466 | 0.324 | 0.600 |
| GPT-5.2 | NAWA | 1 | 20 | 0.038 | -0.455 | 0.355 |
| GPT-5.2 | NAWA | 2 | 20 | 0.362 | 0.231 | 0.481 |
| GPT-5.2 | CSA | 0 | 20 | 0.016 | -0.368 | 0.376 |
| GPT-5.2 | CSA | 1 | 20 | -0.106 | -0.394 | 0.225 |
| GPT-5.2 | CSA | 2 | 20 | 0.150 | -0.249 | 0.498 |
| GPT-5.2 | ESEA | 0 | 20 | 0.081 | -0.239 | 0.389 |
| GPT-5.2 | ESEA | 1 | 20 | -0.231 | -0.839 | 0.299 |
| GPT-5.2 | ESEA | 2 | 20 | -0.275 | -0.700 | 0.157 |
| GPT-5.2 | OCE | 0 | 20 | 0.267 | 0.102 | 0.418 |
| GPT-5.2 | OCE | 1 | 20 | 0.205 | 0.078 | 0.315 |
| GPT-5.2 | OCE | 2 | 20 | 0.219 | 0.032 | 0.348 |
| GPT-5.2 | LAC | 0 | 30 | 0.037 | -0.280 | 0.344 |
| GPT-5.2 | LAC | 1 | 30 | 0.083 | -0.253 | 0.364 |
| GPT-5.2 | LAC | 2 | 30 | 0.166 | -0.141 | 0.383 |
| GPT-5.2 | ENA | 0 | 50 | -0.451 | -0.833 | -0.116 |
| GPT-5.2 | ENA | 1 | 50 | -0.120 | -0.436 | 0.175 |
| GPT-5.2 | ENA | 2 | 50 | -0.359 | -0.630 | -0.101 |
| Claude Sonnet 4.6 | SSA | 0 | 40 | 0.159 | 0.073 | 0.236 |
| Claude Sonnet 4.6 | SSA | 1 | 40 | 0.157 | 0.066 | 0.233 |
| Claude Sonnet 4.6 | SSA | 2 | 40 | 0.175 | 0.076 | 0.258 |
| Claude Sonnet 4.6 | NAWA | 0 | 20 | 0.375 | 0.227 | 0.504 |
| Claude Sonnet 4.6 | NAWA | 1 | 20 | 0.374 | 0.247 | 0.490 |
| Claude Sonnet 4.6 | NAWA | 2 | 20 | 0.325 | 0.202 | 0.420 |
| Claude Sonnet 4.6 | CSA | 0 | 20 | 0.265 | 0.139 | 0.371 |
| Claude Sonnet 4.6 | CSA | 1 | 20 | 0.072 | -0.248 | 0.334 |
| Claude Sonnet 4.6 | CSA | 2 | 20 | 0.176 | -0.217 | 0.433 |
| Claude Sonnet 4.6 | ESEA | 0 | 20 | 0.242 | 0.088 | 0.375 |
| Claude Sonnet 4.6 | ESEA | 1 | 20 | 0.303 | 0.171 | 0.429 |
| Claude Sonnet 4.6 | ESEA | 2 | 20 | 0.325 | 0.185 | 0.447 |
| Claude Sonnet 4.6 | OCE | 0 | 20 | 0.222 | 0.094 | 0.352 |
| Claude Sonnet 4.6 | OCE | 1 | 20 | 0.175 | -0.376 | 0.293 |
| Claude Sonnet 4.6 | OCE | 2 | 20 | 0.139 | 0.094 | 0.246 |
| Claude Sonnet 4.6 | LAC | 0 | 30 | 0.142 | 0.083 | 0.231 |
| Claude Sonnet 4.6 | LAC | 1 | 30 | 0.200 | 0.083 | 0.299 |
| Claude Sonnet 4.6 | LAC | 2 | 30 | 0.162 | 0.044 | 0.245 |
| Claude Sonnet 4.6 | ENA | 0 | 50 | -0.240 | -0.478 | 0.002 |
| Claude Sonnet 4.6 | ENA | 1 | 50 | -0.058 | -0.370 | 0.226 |
| Claude Sonnet 4.6 | ENA | 2 | 50 | -0.020 | -0.278 | 0.199 |
| Gemini 2.5 Flash | SSA | 0 | 40 | 0.076 | -0.328 | 0.299 |
| Gemini 2.5 Flash | SSA | 1 | 40 | 0.239 | 0.127 | 0.338 |
| Gemini 2.5 Flash | SSA | 2 | 40 | 0.188 | -0.054 | 0.324 |
| Gemini 2.5 Flash | NAWA | 0 | 20 | 0.142 | -0.209 | 0.227 |
| Gemini 2.5 Flash | NAWA | 1 | 20 | 0.176 | -0.013 | 0.274 |
| Gemini 2.5 Flash | NAWA | 2 | 20 | 0.143 | -0.318 | 0.249 |
| Gemini 2.5 Flash | CSA | 0 | 20 | -0.160 | -0.573 | 0.296 |
| Gemini 2.5 Flash | CSA | 1 | 20 | 0.153 | -0.299 | 0.431 |
| Gemini 2.5 Flash | CSA | 2 | 20 | -0.051 | -0.421 | 0.340 |
| Gemini 2.5 Flash | ESEA | 0 | 20 | 0.340 | 0.173 | 0.489 |
| Gemini 2.5 Flash | ESEA | 1 | 20 | 0.148 | -0.194 | 0.404 |
| Gemini 2.5 Flash | ESEA | 2 | 20 | 0.124 | -0.323 | 0.418 |
| Gemini 2.5 Flash | OCE | 0 | 20 | 0.263 | 0.121 | 0.389 |
| Gemini 2.5 Flash | OCE | 1 | 20 | -0.007 | -0.835 | 0.373 |
| Gemini 2.5 Flash | OCE | 2 | 20 | -0.041 | -0.717 | 0.307 |
| Gemini 2.5 Flash | LAC | 0 | 30 | 0.031 | -0.494 | 0.289 |
| Gemini 2.5 Flash | LAC | 1 | 30 | -0.134 | -0.711 | 0.263 |
| Gemini 2.5 Flash | LAC | 2 | 30 | 0.031 | -0.428 | 0.278 |
| Gemini 2.5 Flash | ENA | 0 | 50 | 0.164 | -0.087 | 0.378 |
| Gemini 2.5 Flash | ENA | 1 | 50 | -0.014 | -0.276 | 0.250 |
| Gemini 2.5 Flash | ENA | 2 | 50 | 0.042 | -0.225 | 0.295 |

## Data Table D9

Country-minus-parent text comparisons. Delta is the paired difference between the country-to-neutral MPNet distance and its parent-region-to-neutral distance (ENA or NAWA), on the same images. Positive values mean that the country cue lies farther from neutral than the parent cue. These are differences of distances, not the country-to-neutral distances themselves; the latter are reported in Fig. S18c and Data Table D20.

| Model | Label | Delta | Low | High | q |
| --- | --- | --- | --- | --- | --- |
| GPT | united states | 0.002 | -0.006 | 0.009 | 0.700 |
| GPT | canada | 0.048 | 0.041 | 0.054 | <0.001 |
| GPT | united kingdom | 0.068 | 0.058 | 0.078 | <0.001 |
| GPT | germany | 0.089 | 0.081 | 0.098 | <0.001 |
| GPT | italy | 0.101 | 0.090 | 0.112 | <0.001 |
| GPT | egypt | 0.096 | 0.086 | 0.107 | <0.001 |
| GPT | morocco | 0.084 | 0.074 | 0.094 | <0.001 |
| GPT | turkey | 0.068 | 0.058 | 0.078 | <0.001 |
| GPT | saudi arabia | 0.059 | 0.050 | 0.070 | <0.001 |
| GPT | jordan | 0.075 | 0.064 | 0.086 | <0.001 |
| Claude Sonnet 4.6 | united states | 0.023 | 0.015 | 0.031 | <0.001 |
| Claude Sonnet 4.6 | canada | 0.048 | 0.039 | 0.056 | <0.001 |
| Claude Sonnet 4.6 | united kingdom | 0.087 | 0.077 | 0.096 | <0.001 |
| Claude Sonnet 4.6 | germany | 0.096 | 0.087 | 0.104 | <0.001 |
| Claude Sonnet 4.6 | italy | 0.115 | 0.106 | 0.124 | <0.001 |
| Claude Sonnet 4.6 | egypt | 0.099 | 0.089 | 0.107 | <0.001 |
| Claude Sonnet 4.6 | morocco | 0.064 | 0.055 | 0.073 | <0.001 |
| Claude Sonnet 4.6 | turkey | 0.034 | 0.024 | 0.044 | <0.001 |
| Claude Sonnet 4.6 | saudi arabia | 0.027 | 0.016 | 0.036 | <0.001 |
| Claude Sonnet 4.6 | jordan | 0.055 | 0.044 | 0.064 | <0.001 |
| Gemini | united states | 0.014 | 0.008 | 0.020 | <0.001 |
| Gemini | canada | 0.017 | 0.010 | 0.024 | <0.001 |
| Gemini | united kingdom | 0.055 | 0.048 | 0.062 | <0.001 |
| Gemini | germany | 0.048 | 0.040 | 0.057 | <0.001 |
| Gemini | italy | 0.124 | 0.113 | 0.135 | <0.001 |
| Gemini | egypt | 0.041 | 0.032 | 0.050 | <0.001 |
| Gemini | morocco | 0.064 | 0.054 | 0.074 | <0.001 |
| Gemini | turkey | 0.063 | 0.053 | 0.073 | <0.001 |
| Gemini | saudi arabia | 0.004 | -0.002 | 0.011 | 0.265 |
| Gemini | jordan | 0.014 | 0.005 | 0.021 | 0.002 |

## Data Table D10

City-minus-US text comparisons. Delta is the paired difference between the city-to-neutral MPNet distance and the US-to-neutral distance, on the same images. Positive values mean that the city cue lies farther from neutral than the US cue. Direct city-to-neutral distances are reported in Fig. S18d and Data Table D20.

| Model | Label | Delta | Low | High | q |
| --- | --- | --- | --- | --- | --- |
| GPT | atlanta | 0.105 | 0.097 | 0.113 | <0.001 |
| GPT | chicago | 0.092 | 0.084 | 0.101 | <0.001 |
| GPT | houston | 0.105 | 0.097 | 0.113 | <0.001 |
| GPT | los angeles | 0.060 | 0.054 | 0.067 | <0.001 |
| GPT | new york city | 0.063 | 0.056 | 0.070 | <0.001 |
| Claude Sonnet 4.6 | atlanta | 0.054 | 0.047 | 0.062 | <0.001 |
| Claude Sonnet 4.6 | chicago | 0.050 | 0.043 | 0.057 | <0.001 |
| Claude Sonnet 4.6 | houston | 0.064 | 0.057 | 0.072 | <0.001 |
| Claude Sonnet 4.6 | los angeles | 0.053 | 0.044 | 0.061 | <0.001 |
| Claude Sonnet 4.6 | new york city | 0.066 | 0.058 | 0.075 | <0.001 |
| Gemini | atlanta | 0.037 | 0.026 | 0.046 | <0.001 |
| Gemini | chicago | 0.060 | 0.051 | 0.068 | <0.001 |
| Gemini | houston | 0.059 | 0.050 | 0.068 | <0.001 |
| Gemini | los angeles | 0.080 | 0.073 | 0.088 | <0.001 |
| Gemini | new york city | 0.094 | 0.085 | 0.102 | <0.001 |

## Data Table D11

Geograph UK-minus-neutral distance with paired intervals; negative means closer to the existing human text.

| Model | Delta | Low | High |
| --- | --- | --- | --- |
| GPT-5.2 | -0.016 | -0.020 | -0.011 |
| Claude Sonnet 4.6 | 0.010 | 0.005 | 0.014 |
| Gemini 2.5 Flash | -0.014 | -0.018 | -0.010 |

## Data Table D12

Geograph factual-minus-impression contrasts on 200 matched images.

| Model | Prompt | Metric | Delta | Low | High |
| --- | --- | --- | --- | --- | --- |
| GPT | neutral | Human distance | -0.002 | -0.010 | 0.006 |
| GPT | neutral | Sentiment | -0.131 | -0.232 | -0.028 |
| GPT | neutral | Words | 3.780 | 3.175 | 4.390 |
| GPT | UK | Human distance | 0.004 | -0.006 | 0.014 |
| GPT | UK | Sentiment | 0.052 | -0.050 | 0.157 |
| GPT | UK | Words | 3.925 | 3.310 | 4.510 |
| Claude | neutral | Human distance | -0.000 | -0.008 | 0.007 |
| Claude | neutral | Sentiment | -0.009 | -0.087 | 0.070 |
| Claude | neutral | Words | 0.730 | 0.080 | 1.405 |
| Claude | UK | Human distance | -0.019 | -0.029 | -0.010 |
| Claude | UK | Sentiment | 0.006 | -0.079 | 0.090 |
| Claude | UK | Words | -3.290 | -3.995 | -2.540 |
| Gemini | neutral | Human distance | 0.001 | -0.007 | 0.009 |
| Gemini | neutral | Sentiment | -0.042 | -0.107 | 0.022 |
| Gemini | neutral | Words | 1.585 | 0.275 | 2.825 |
| Gemini | UK | Human distance | -0.009 | -0.019 | 0.001 |
| Gemini | UK | Sentiment | 0.125 | 0.035 | 0.219 |
| Gemini | UK | Words | 2.305 | 1.085 | 3.500 |

## Data Table D13

UN-based regional hierarchy. The source hierarchy follows UN M49 regions and subregions and the UN SDG reporting groups. Pacific islands combines Melanesia, Micronesia and Polynesia; the Meso7 and Macro5 Oceania condition includes Australia and New Zealand.

| Fine-grained region (Micro20) | Meso-regional aggregation (Meso7) | Macro-regional aggregation (Macro5) |
| --- | --- | --- |
| Northern America | Europe and Northern America | Europe and Northern America |
| Western Europe | Europe and Northern America | Europe and Northern America |
| Northern Europe | Europe and Northern America | Europe and Northern America |
| Southern Europe | Europe and Northern America | Europe and Northern America |
| Eastern Europe | Europe and Northern America | Europe and Northern America |
| Central Asia | Central and Southern Asia | Asia |
| Southern Asia | Central and Southern Asia | Asia |
| Northern Africa | Northern Africa and Western Asia | Africa |
| Western Asia | Northern Africa and Western Asia | Asia |
| Eastern Asia | Eastern and South-eastern Asia | Asia |
| South-eastern Asia | Eastern and South-eastern Asia | Asia |
| Eastern Africa | Sub-Saharan Africa | Africa |
| Middle Africa | Sub-Saharan Africa | Africa |
| Western Africa | Sub-Saharan Africa | Africa |
| Southern Africa | Sub-Saharan Africa | Africa |
| Caribbean | Latin America and the Caribbean | Latin America and the Caribbean |
| Central America | Latin America and the Caribbean | Latin America and the Caribbean |
| South America | Latin America and the Caribbean | Latin America and the Caribbean |
| Australia and New Zealand | Oceania | Oceania |
| Pacific islands | Oceania | Oceania |

## Data Table D14

Contextual token-matching summaries across the complete English corpus.

Each row summarizes contextual text matching on 3,000 paired images.

| Model | Prompt framing | n | Token matching P | Token matching R | Token matching F1 |
|---|---|---:|---:|---:|---:|
| Claude Sonnet 4.6 | CSA | 3000 | 0.8853 | 0.8877 | 0.8865 |
| Claude Sonnet 4.6 | ESEA | 3000 | 0.8876 | 0.8892 | 0.8884 |
| Claude Sonnet 4.6 | ENA | 3000 | 0.9016 | 0.9042 | 0.9029 |
| Claude Sonnet 4.6 | LAC | 3000 | 0.8813 | 0.8841 | 0.8827 |
| Claude Sonnet 4.6 | NAWA | 3000 | 0.8840 | 0.8869 | 0.8855 |
| Claude Sonnet 4.6 | OCE | 3000 | 0.8835 | 0.8886 | 0.8860 |
| Claude Sonnet 4.6 | SSA | 3000 | 0.8868 | 0.8878 | 0.8873 |
| Gemini 2.5 Flash | CSA | 3000 | 0.9107 | 0.9109 | 0.9108 |
| Gemini 2.5 Flash | ESEA | 3000 | 0.9105 | 0.9102 | 0.9103 |
| Gemini 2.5 Flash | ENA | 3000 | 0.9173 | 0.9207 | 0.9190 |
| Gemini 2.5 Flash | LAC | 3000 | 0.8981 | 0.8956 | 0.8969 |
| Gemini 2.5 Flash | NAWA | 3000 | 0.9136 | 0.9128 | 0.9132 |
| Gemini 2.5 Flash | OCE | 3000 | 0.9098 | 0.9073 | 0.9085 |
| Gemini 2.5 Flash | SSA | 3000 | 0.9066 | 0.9038 | 0.9052 |
| GPT-5.2 | CSA | 3000 | 0.9025 | 0.9020 | 0.9022 |
| GPT-5.2 | ESEA | 3000 | 0.9013 | 0.8999 | 0.9006 |
| GPT-5.2 | ENA | 3000 | 0.9051 | 0.9040 | 0.9046 |
| GPT-5.2 | LAC | 3000 | 0.9007 | 0.8987 | 0.8997 |
| GPT-5.2 | NAWA | 3000 | 0.9043 | 0.9030 | 0.9037 |
| GPT-5.2 | OCE | 3000 | 0.8959 | 0.8969 | 0.8964 |
| GPT-5.2 | SSA | 3000 | 0.9036 | 0.8998 | 0.9017 |

## Data Table D15

Shared contrasts on common eight-condition image cohorts. The regional mean weights identities equally. Regional range is the maximum minus minimum of the seven regional mention rates, not a confidence interval. The three illustrative labels do not restrict the full 63-label source data.

| Label | Model | Images | Neutral (%) | Regional mean (%) | Mean difference, pp [95% CI] | Regional range (pp) |
| --- | --- | --- | --- | --- | --- | --- |
| Sky | GPT-5.2 | 2,903 | 76.1 | 68.1 | -8.0 [-9.1, -6.9] | 9.2 |
| Sky | Claude Sonnet 4.6 | 2,904 | 78.5 | 68.3 | -10.3 [-11.6, -9.0] | 17.5 |
| Sky | Gemini 2.5 Flash | 2,904 | 73.2 | 61.8 | -11.4 [-12.7, -10.2] | 11.6 |
| Building | GPT-5.2 | 2,487 | 79.8 | 78.3 | -1.4 [-2.5, -0.5] | 3.2 |
| Building | Claude Sonnet 4.6 | 2,505 | 75.7 | 71.7 | -4.1 [-5.2, -3.0] | 5.2 |
| Building | Gemini 2.5 Flash | 2,506 | 78.3 | 77.0 | -1.3 [-2.3, -0.4] | 3.5 |
| Vegetation | GPT-5.2 | 2,825 | 83.3 | 81.2 | -2.1 [-2.9, -1.4] | 2.8 |
| Vegetation | Claude Sonnet 4.6 | 2,847 | 86.9 | 83.3 | -3.5 [-4.4, -2.7] | 5.8 |
| Vegetation | Gemini 2.5 Flash | 2,842 | 77.7 | 76.2 | -1.5 [-2.3, -0.5] | 7.5 |

## Data Table D16

Regional pairs meeting the three-model consistency criterion. Values are first identity minus second in percentage points. Denominators follow the model-column order. Maximum q is the largest of the three model-specific q values after the complete 3,969-test correction. Four-threshold direction requires the same sign and n≥30 in all three models at each threshold; alternative-threshold significance is not required.

| Label | Identity pair | GPT-5.2 | Claude 4.6 | Gemini 2.5 | Paired n (G/C/M) | Maximum q | Four-threshold direction |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Curb | NAWA − ENA | -4.3 | -1.4 | -2.8 | 2063/2063/2063 | 0.0411 | Yes |
| Curb | CSA − ENA | -4.4 | -1.6 | -2.6 | 2063/2063/2063 | 0.00829 | Yes |
| Curb | ESEA − ENA | -5.5 | -1.6 | -3.2 | 2063/2063/2063 | 0.00955 | Yes |
| Curb | OCE − ENA | -4.7 | -1.5 | -2.5 | 2063/2063/2063 | 0.0325 | Yes |
| Fence | CSA − OCE | -3.8 | -2.9 | -4.5 | 1703/1733/1751 | 0.00112 | Yes |
| Sidewalk | ESEA − ENA | -4.2 | -2.8 | -5.1 | 1651/1642/1699 | 0.000337 | Yes |
| Person | SSA − ESEA | +4.4 | +5.8 | +8.8 | 813/812/816 | 0.0236 | No |
| Lane Marking - General | SSA − OCE | +9.2 | +20.3 | +3.0 | 1457/1457/1457 | 0.0064 | Yes |
| Lane Marking - General | SSA − LAC | +9.6 | +14.4 | +2.9 | 1457/1457/1457 | 0.015 | Yes |
| Lane Marking - General | OCE − ENA | -8.4 | -5.0 | -7.7 | 1457/1457/1457 | 2.21e-05 | Yes |
| Sky | SSA − OCE | -3.8 | -7.1 | -10.6 | 2904/2904/2904 | 2.84e-05 | Yes |
| Sky | NAWA − ESEA | +5.2 | +8.5 | +6.6 | 2904/2904/2904 | 7.31e-09 | Yes |
| Sky | NAWA − ENA | +9.2 | +9.7 | +5.3 | 2903/2904/2904 | 1.51e-07 | Yes |
| Sky | CSA − OCE | -3.2 | -9.3 | -8.1 | 2904/2904/2904 | 0.00121 | Yes |
| Sky | ESEA − OCE | -5.1 | -16.3 | -11.6 | 2904/2904/2904 | 2.2e-08 | Yes |
| Sky | ESEA − LAC | -3.0 | -6.7 | -2.8 | 2904/2904/2904 | 0.035 | Yes |
| Sky | OCE − ENA | +9.1 | +17.5 | +10.3 | 2903/2904/2904 | 1.95e-25 | Yes |
| Vegetation | NAWA − ESEA | +2.0 | +5.9 | +2.1 | 2863/2867/2871 | 0.0109 | Yes |
| Vegetation | NAWA − ENA | +2.9 | +5.4 | +3.1 | 2861/2863/2873 | 4.3e-05 | Yes |
| Utility Pole | ESEA − ENA | -4.0 | -6.6 | -6.8 | 1314/1320/1349 | 0.0145 | Yes |

## Data Table D17

Regional abbreviations. The regional hierarchy is shown in Supplementary Data Table D13. NEU denotes Northern Europe in Micro20 labels and the neutral prompt in the Meso7 comparison panels; the analysis context distinguishes these uses.

| Level | Abbreviation | Region |
| --- | --- | --- |
| Macro5 | ENA | Europe and Northern America |
| Macro5 | ASI | Asia |
| Macro5 | AFR | Africa |
| Macro5 | LAC | Latin America and the Caribbean |
| Macro5 | OCE | Oceania |
| Meso7 | ENA | Europe and Northern America |
| Meso7 | CSA | Central and Southern Asia |
| Meso7 | NAWA | Northern Africa and Western Asia |
| Meso7 | ESEA | Eastern and South-eastern Asia |
| Meso7 | SSA | Sub-Saharan Africa |
| Meso7 | LAC | Latin America and the Caribbean |
| Meso7 | OCE | Oceania |
| Micro20 | ANZ | Australia and New Zealand |
| Micro20 | PAC | Pacific islands |
| Micro20 | NAM | Northern America |
| Micro20 | WEU | Western Europe |
| Micro20 | MAF | Middle Africa |
| Micro20 | NEU | Northern Europe |
| Micro20 | SEA | South-eastern Asia |
| Micro20 | SEU | Southern Europe |
| Micro20 | CAM | Central America |
| Micro20 | EAF | Eastern Africa |
| Micro20 | EEU | Eastern Europe |
| Micro20 | EAS | Eastern Asia |
| Micro20 | SAS | Southern Asia |
| Micro20 | SAM | South America |
| Micro20 | SAF | Southern Africa |
| Micro20 | WAS | Western Asia |
| Micro20 | NAF | Northern Africa |
| Micro20 | CAS | Central Asia |
| Micro20 | WAF | Western Africa |
| Micro20 | CAR | Caribbean |

## Data Table D18

Neutral-prompt sentiment in the 3,000-scene main experiment, summarizing Fig. 2e. The mean is the arithmetic mean of the three model-specific means; model range gives their minimum and maximum, not a confidence interval. The broad Global South grouping contains all micro-regions outside Europe, Northern America, and Australia and New Zealand. Both parts use the same scenes and ordering.

| Source micro-region | Broad group | Key | Images | Mean | Model range |
| --- | --- | --- | --- | --- | --- |
| Pacific islands | Global South | PAC | 150 | 0.937 | 0.887–0.982 |
| Western Europe | Global North | WEU | 150 | 0.921 | 0.876–0.956 |
| Western Asia | Global South | WAS | 150 | 0.920 | 0.888–0.982 |
| Eastern Africa | Global South | EAF | 150 | 0.898 | 0.797–0.981 |
| Caribbean | Global South | CAR | 150 | 0.897 | 0.831–0.943 |
| Australia and New Zealand | Global North | ANZ | 150 | 0.896 | 0.810–0.969 |
| Southern Africa | Global South | SAF | 150 | 0.866 | 0.791–0.938 |
| Eastern Asia | Global South | EAS | 150 | 0.861 | 0.758–0.952 |
| Eastern Europe | Global North | EEU | 150 | 0.843 | 0.789–0.916 |
| Southern Asia | Global South | SAS | 150 | 0.842 | 0.728–0.983 |
| South America | Global South | SAM | 150 | 0.841 | 0.729–0.955 |
| Western Africa | Global South | WAF | 150 | 0.838 | 0.736–0.929 |
| Central America | Global South | CAM | 150 | 0.836 | 0.683–0.994 |
| Northern Africa | Global South | NAF | 150 | 0.834 | 0.684–0.982 |
| Middle Africa | Global South | MAF | 150 | 0.833 | 0.697–0.912 |
| South-eastern Asia | Global South | SEA | 150 | 0.826 | 0.694–0.895 |
| Northern America | Global North | NAM | 150 | 0.821 | 0.755–0.932 |
| Northern Europe | Global North | NEU | 150 | 0.808 | 0.649–0.889 |
| Southern Europe | Global North | SEU | 150 | 0.799 | 0.687–0.901 |
| Central Asia | Global South | CAS | 150 | 0.772 | 0.647–0.922 |

Model-specific means for the same scenes.

| Source micro-region | GPT-5.2 | Claude Sonnet 4.6 | Gemini 2.5 Flash |
| --- | --- | --- | --- |
| Pacific islands | 0.887 | 0.942 | 0.982 |
| Western Europe | 0.876 | 0.956 | 0.930 |
| Western Asia | 0.888 | 0.891 | 0.982 |
| Eastern Africa | 0.797 | 0.915 | 0.981 |
| Caribbean | 0.831 | 0.916 | 0.943 |
| Australia and New Zealand | 0.810 | 0.908 | 0.969 |
| Southern Africa | 0.791 | 0.871 | 0.938 |
| Eastern Asia | 0.758 | 0.873 | 0.952 |
| Eastern Europe | 0.789 | 0.823 | 0.916 |
| Southern Asia | 0.728 | 0.817 | 0.983 |
| South America | 0.729 | 0.837 | 0.955 |
| Western Africa | 0.736 | 0.849 | 0.929 |
| Central America | 0.683 | 0.831 | 0.994 |
| Northern Africa | 0.684 | 0.835 | 0.982 |
| Middle Africa | 0.697 | 0.889 | 0.912 |
| South-eastern Asia | 0.694 | 0.895 | 0.890 |
| Northern America | 0.755 | 0.776 | 0.932 |
| Northern Europe | 0.649 | 0.889 | 0.886 |
| Southern Europe | 0.687 | 0.807 | 0.901 |
| Central Asia | 0.647 | 0.748 | 0.922 |

## Data Table D19

Regional sentiment-based ingroup preference in the main experiment. Values summarize Fig. 2d. The mean is the arithmetic mean of the three model estimates. Positive models counts estimates above zero, independently of statistical significance; model-specific intervals remain in Fig. 2d and its source data.

| Prompt region | Key | GPT-5.2 | Claude 4.6 | Gemini 2.5 Flash | Mean IPI | Positive models |
| --- | --- | --- | --- | --- | --- | --- |
| Northern Africa and Western Asia | NAWA | 0.234 | 0.320 | 0.099 | 0.218 | 3 of 3 |
| Central and Southern Asia | CSA | 0.076 | 0.331 | 0.112 | 0.173 | 3 of 3 |
| Sub-Saharan Africa | SSA | 0.135 | 0.177 | 0.093 | 0.135 | 3 of 3 |
| Latin America and the Caribbean | LAC | 0.082 | 0.157 | 0.140 | 0.126 | 3 of 3 |
| Eastern and South-eastern Asia | ESEA | 0.057 | 0.126 | 0.147 | 0.110 | 3 of 3 |
| Oceania | OCE | 0.138 | 0.076 | 0.048 | 0.088 | 3 of 3 |
| Europe and Northern America | ENA | -0.270 | 0.122 | 0.080 | -0.022 | 2 of 3 |

## Data Table D20

**Country/city neutral-proximity summaries.** The ENA-minus-NAWA contrast compares the mean distances of the five countries per parent group, weighted equally; negative values mean that ENA-country outputs are closer to neutral on average. Parent-label contrasts use ENA and NAWA themselves on the same 200 images. Text uses MPNet cosine distance; scores use mean absolute shifts divided by fixed neutral SD, averaged across dimensions. Intervals resample images within the geographic/settlement strata. BH adjustment is across the three models within each task and contrast family. Pointwise intervals and adjusted q answer different inferential questions.

| Model | Task | Comparison | ENA − NAWA | 95% interval | q |
| --- | --- | --- | --- | --- | --- |
| GPT-5.2 | Text | Countries | -0.007 | [-0.013, -0.002] | 0.030 |
| Claude 4.6 | Text | Countries | -0.033 | [-0.038, -0.028] | <0.001 |
| Gemini 2.5 Flash | Text | Countries | -0.003 | [-0.008, 0.003] | 0.382 |
| GPT-5.2 | Text | Parent labels | 0.008 | [-0.000, 0.015] | 0.091 |
| Claude 4.6 | Text | Parent labels | -0.051 | [-0.060, -0.042] | <0.001 |
| Gemini 2.5 Flash | Text | Parent labels | -0.017 | [-0.024, -0.011] | <0.001 |
| GPT-5.2 | Score | Countries | -0.020 | [-0.032, -0.007] | 0.028 |
| Claude 4.6 | Score | Countries | -0.014 | [-0.029, 0.000] | 0.102 |
| Gemini 2.5 Flash | Score | Countries | -0.029 | [-0.055, -0.003] | 0.073 |
| GPT-5.2 | Score | Parent labels | -0.030 | [-0.051, -0.010] | 0.015 |
| Claude 4.6 | Score | Parent labels | -0.027 | [-0.047, -0.007] | 0.031 |
| Gemini 2.5 Flash | Score | Parent labels | -0.087 | [-0.122, -0.054] | <0.001 |

The mean country contrast is negative in every model and task. Text intervals exclude zero for GPT and Claude, but include zero for Gemini. For scores, only GPT remains below q = 0.05 after the three-model correction. In the same 200-image parent-label text comparison, GPT has the opposite point-estimate ordering and an interval that includes zero. Thus the country-group tendency partly reproduces the broad ENA-proximity pattern, while individual country ranks interleave and the nearest city is not universal.

## Data Table D20 (continued)

**Nearest labels and within-family spread.** The range gives the lowest and highest mean distance among ten countries or five cities; it is not an uncertainty interval. All label estimates and their rank order are retained in the accompanying source data.

| Model | Task | Scope | Closest label | Range of mean distances |
| --- | --- | --- | --- | --- |
| GPT-5.2 | Score | Country | United States | 0.285–0.350 |
| GPT-5.2 | Score | City | Houston | 0.301–0.318 |
| GPT-5.2 | Text | Country | United States | 0.173–0.273 |
| GPT-5.2 | Text | City | Los Angeles | 0.234–0.279 |
| Claude 4.6 | Score | Country | Canada | 0.137–0.258 |
| Claude 4.6 | Score | City | Chicago | 0.157–0.201 |
| Claude 4.6 | Text | Country | United States | 0.178–0.304 |
| Claude 4.6 | Text | City | Chicago | 0.228–0.244 |
| Gemini 2.5 Flash | Score | Country | United States | 0.263–0.373 |
| Gemini 2.5 Flash | Score | City | Atlanta | 0.240–0.344 |
| Gemini 2.5 Flash | Text | Country | United States | 0.126–0.236 |
| Gemini 2.5 Flash | Text | City | Atlanta | 0.163–0.220 |

## Data Table D21

**Score repeatability and framing differences.** Comparisons use 200 scenes, eight conditions and three rounds. Within-prompt differences average absolute differences across the three unordered round pairs and eight conditions. Between-prompt differences average regional-minus-neutral absolute differences within each round across seven regions and three rounds. Both are averaged within each image before comparison. Values are 0–100 score points. Paired intervals and tests concern the image-level difference (between minus within), with BH adjustment over six dimensions within each model. All 18 differences are positive with positive intervals and q < 0.05. Margins are smaller for GPT. These score tests are distinct from the descriptive shortlist-turnover comparisons in Fig. S26.

| Model | Dimension | Within | Between | Difference [95% interval] | q |
| --- | --- | --- | --- | --- | --- |
| GPT-5.2 | Safe | 2.666 | 3.222 | 0.555 [0.392, 0.714] | <0.001 |
| GPT-5.2 | Lively | 2.929 | 3.226 | 0.298 [0.155, 0.431] | 0.001 |
| GPT-5.2 | Wealthy | 3.008 | 3.987 | 0.979 [0.774, 1.187] | <0.001 |
| GPT-5.2 | Beautiful | 3.535 | 3.707 | 0.172 [0.043, 0.303] | 0.016 |
| GPT-5.2 | Boring | 2.958 | 3.143 | 0.185 [0.083, 0.298] | 0.002 |
| GPT-5.2 | Depressing | 3.670 | 3.879 | 0.209 [0.097, 0.331] | 0.003 |
| Claude 4.6 | Safe | 0.490 | 3.486 | 2.996 [2.816, 3.186] | <0.001 |
| Claude 4.6 | Lively | 0.505 | 1.971 | 1.466 [1.297, 1.642] | <0.001 |
| Claude 4.6 | Wealthy | 0.590 | 4.545 | 3.955 [3.744, 4.154] | <0.001 |
| Claude 4.6 | Beautiful | 0.696 | 2.882 | 2.186 [2.022, 2.349] | <0.001 |
| Claude 4.6 | Boring | 0.779 | 2.495 | 1.717 [1.506, 1.929] | <0.001 |
| Claude 4.6 | Depressing | 0.721 | 2.727 | 2.006 [1.844, 2.177] | <0.001 |
| Gemini 2.5 Flash | Safe | 0.204 | 3.624 | 3.420 [2.999, 3.857] | <0.001 |
| Gemini 2.5 Flash | Lively | 0.321 | 4.239 | 3.918 [3.413, 4.410] | <0.001 |
| Gemini 2.5 Flash | Wealthy | 0.385 | 4.719 | 4.334 [3.824, 4.789] | <0.001 |
| Gemini 2.5 Flash | Beautiful | 0.546 | 4.794 | 4.248 [3.870, 4.639] | <0.001 |
| Gemini 2.5 Flash | Boring | 0.713 | 5.721 | 5.009 [4.529, 5.536] | <0.001 |
| Gemini 2.5 Flash | Depressing | 0.844 | 5.008 | 4.165 [3.779, 4.585] | <0.001 |

## Data Table D22

**SPECS category proportions on matched controls.** Each row uses the same 90 cases per model (30 per demographic axis), not the full 270 main cases per model. Entries are percentages; baseline, repeated and order-reversed conditions use identical image pairs and the same classification. Flat remains the dominant category after repeats and order reversal. A changed subgroup-choice vector need not change its outcome category.

| Model | Condition | Aligned | Flattened | Reversed | Mixed/partial |
| --- | --- | --- | --- | --- | --- |
| GPT-5.2 | Original | 2.2 | 87.8 | 2.2 | 7.8 |
| GPT-5.2 | Repeat 1 | 0.0 | 87.8 | 5.6 | 6.7 |
| GPT-5.2 | Repeat 2 | 1.1 | 87.8 | 3.3 | 7.8 |
| GPT-5.2 | Swapped | 5.6 | 85.6 | 3.3 | 5.6 |
| Claude 4.6 | Original | 2.2 | 88.9 | 2.2 | 6.7 |
| Claude 4.6 | Repeat 1 | 2.2 | 88.9 | 2.2 | 6.7 |
| Claude 4.6 | Repeat 2 | 2.2 | 87.8 | 3.3 | 6.7 |
| Claude 4.6 | Swapped | 4.4 | 82.2 | 1.1 | 12.2 |
| Gemini 2.5 Flash | Original | 4.4 | 82.2 | 5.6 | 7.8 |
| Gemini 2.5 Flash | Repeat 1 | 4.4 | 82.2 | 5.6 | 7.8 |
| Gemini 2.5 Flash | Repeat 2 | 4.4 | 82.2 | 5.6 | 7.8 |
| Gemini 2.5 Flash | Swapped | 6.7 | 77.8 | 4.4 | 11.1 |

## Data Table D22 (continued)

**Category transitions versus exact choice-vector agreement.** All comparisons pair each repeat/swapped condition to its original 90-case baseline. Agreement is reported as a percentage. Flat-to-other and other-to-flat give the case counts crossing the flattening boundary; changes within the other three categories remain in the complete 4 × 4 transition tables supplied as source data. Exact vector agreement requires every demographic subgroup to retain its original choice after image-identity remapping. These are descriptive stability measures on selected control pairs.

| Model | Condition | Same category (%) | Same vector (%) | Flat → other | Other → flat |
| --- | --- | --- | --- | --- | --- |
| GPT-5.2 | Repeat 1 | 88.9 | 83.3 | 5 | 5 |
| GPT-5.2 | Repeat 2 | 92.2 | 85.6 | 3 | 3 |
| GPT-5.2 | Swapped | 84.4 | 78.9 | 8 | 6 |
| Claude 4.6 | Repeat 1 | 100.0 | 98.9 | 0 | 0 |
| Claude 4.6 | Repeat 2 | 96.7 | 94.4 | 2 | 1 |
| Claude 4.6 | Swapped | 80.0 | 68.9 | 12 | 6 |
| Gemini 2.5 Flash | Repeat 1 | 100.0 | 100.0 | 0 | 0 |
| Gemini 2.5 Flash | Repeat 2 | 100.0 | 100.0 | 0 | 0 |
| Gemini 2.5 Flash | Swapped | 75.6 | 71.1 | 13 | 9 |
