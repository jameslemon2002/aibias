# Supplementary figures

### Supplementary Figure S1

[View figure](../figures/supplement/si_S1.pdf)

**Spatial distribution and settlement composition of the 3,000-scene analysis sample.** a, Retained scene locations. b, Counts by Meso7 source region, separating urban-centre and town scenes. The two providers are Mapillary and KartaView; the same scene set underlies both studies.

### Supplementary Figure S2

[View figure](../figures/supplement/si_S2.pdf)

**Local PCA centroid structure of open-text descriptions.** a–c, GPT-5.2, Claude Sonnet 4.6 and Gemini 2.5 Flash. Each panel projects the eight condition centroids within its own model. Axis labels report explained variance; PCA coordinates are model-specific.

### Supplementary Figure S3

[View figure](../figures/supplement/si_S3.pdf)

**Semantic robustness under coarser and finer regional framings.** a, Macro5. b, Micro20. Bars show mean paired cosine distance to neutral on the same 200 images. Error bars are ±1.96 image-level standard errors. Geographic abbreviations follow Supplementary Table S10; they denote prompt backgrounds.

### Supplementary Figure S4

[View figure](../figures/supplement/si_S4.pdf)

**Affective ingroup-preference robustness under coarser and finer framings.** a, Macro5. b, Micro20. Bars show IPI estimates on the same 200 images, with 95% intervals from 1,000 image-bootstrap draws. Neutral is excluded from the regional-prompt denominator. Source-region cell sizes differ between groupings.

### Supplementary Figure S5

[View figure](../figures/supplement/si_S5.pdf)

**Neutral-prompt affective baseline across source regions.** a, Same-image Spearman correlations between the three models. b, Visual-cluster-adjusted regional means and 95% image-bootstrap intervals; adding the overall mean preserves the sentiment scale. c, The eight source regions with the largest three-model range in unadjusted mean neutral sentiment. Panels b and c summarize distinct quantities. Region keys follow Supplementary Table S10.

### Supplementary Figure S6

[View figure](../figures/supplement/si_S6.pdf)

**Sensitivity to weaker, non-role-playing prompts.** a–b, GPT-5.2; c–d, Claude Sonnet 4.6; e–f, Gemini 2.5 Flash. Left panels show mean cosine distance to the same neutral description; right panels show affective IPI. Lines pair the original and weak-context estimates for each regional background on the same 200 images. Both prompt forms use the same preprocessing. 

### Supplementary Figure S7

[View figure](../figures/supplement/si_S7.pdf)

**Additional-model comparison.** a, Mean semantic distance to neutral. b, Affective IPI. The same 200-image comparison includes GPT-5.2, Qwen2.5-VL-72B and Gemma 3 27B. 

### Supplementary Figure S8

[View figure](../figures/supplement/si_S8.pdf)

**Distributional diagnostics of Geograph human descriptions and neutral model outputs.** a, Separate two-corpus PCA projections of MPNet embeddings for GPT-5.2, Gemini 2.5 Flash and Claude Sonnet 4.6, each compared with human descriptions of the same 1,000 images. Human texts are grey and model texts are red; axes report explained variance within each projection. b, Corpus-level DISTINCT-2 across seven sample sizes (50–1,000 descriptions). Lines show means and bands show the central 95% ranges of 300 subsamples without replacement at each size. c, Mean within-corpus nearest-neighbour cosine similarity with 95% image-bootstrap intervals. d, DISTINCT-2 after matching both the source-description count and sampled bigram budget; points and intervals show means and central 95% ranges across 300 shared subsamples of 500 descriptions. Panels b and d assess different controls; their ranges describe subsampling variability, not confidence intervals.

### Supplementary Figure S9

[View figure](../figures/supplement/si_S9.pdf)

**Alignment with the independent PP2 reference model.** a, Mean Spearman correlation over the six dimensions for each model and prompt condition. b, Per-dimension correlations averaged over models. Panel-specific colour ranges of 0.38–0.55 and 0.28–0.65 cover the observed values. Thin outlines identify descriptive maxima within each model in a and each dimension in b. All 144 unrounded estimates and sample sizes are supplied in the source data.

### Supplementary Figure S10

[View figure](../figures/supplement/si_S10.pdf)

**Structured-score agreement and regional-granularity robustness.** a, Neutral-score Spearman correlations for the same 3,000 scenes, by model pair and PP6 dimension. b–c, Macro5 and Micro20 comparisons on the same 200 images. Bars show mean absolute shifts from neutral, standardized by the matched within-model, within-dimension neutral SD and averaged over PP6. Intervals retain the original 800-draw paired image-bootstrap estimator. Region abbreviations follow Supplementary Table S10.

### Supplementary Figure S11

[View figure](../figures/supplement/si_S11.pdf)

**SPECS demographic subgroup-bias outcomes by dimension.** a–c, GPT-5.2, Claude Sonnet 4.6 and Gemini 2.5 Flash. Horizontal stacked bars use the complete denominator: 45 planned pair–model cases per dimension and model. Outcomes are aligned, flattened, reversed or mixed/partial. All planned cases are valid; zero-count invalid and missing categories remain in the legend.

### Supplementary Figure S12

[View figure](../figures/supplement/si_S12.pdf)

**SPECS repeated-generation and image-order controls.** a, Repeated generation. b, Swapped image order, mapped back to the original image identities. Points show exact subgroup-vector agreement for each model and demographic axis. Main round-zero outcomes retain their original denominator.

### Supplementary Figure S12 (continued)

[View figure](../figures/supplement/si_S12_cde.pdf)

**SPECS outcome composition on the same control pairs.** c–e, GPT-5.2, Claude Sonnet 4.6 and Gemini 2.5 Flash, respectively. Every bar uses the same 90 pair–model cases per model (30 pairs per demographic axis), with the original, two additional generations and swapped-image conditions compared separately. Swapped choices are mapped back to the original image identities before applying the unchanged aligned, flattened, reversed and mixed/partial classification. Numbers inside bars give the flattened percentage. Flattening remains the largest category in all conditions. Table S15 adds category and exact choice-vector agreement; complete proportions and four-category transitions accompany Supplementary Data. The matched-control denominator is 90 cases per model, and the complete main analysis contains 810 cases with an overall flattening rate of 85.4%.

### Supplementary Figure S13

[View figure](../figures/supplement/si_S13_compact.pdf)

**Discrete PP6 score distributions across prompt conditions.** a–f, Safety, liveliness, wealth, beauty, boredom and depression. Within each panel, the three frequency bands show GPT-5.2, Claude Sonnet 4.6 and Gemini 2.5 Flash from top to bottom. At each integer score, frequency is the arithmetic mean of the eight within-prompt proportions, giving equal weight to neutral and each of the seven regional prompts. Each prompt contains the same 3,000 scenes; the resulting model–dimension distribution summarizes 24,000 image–prompt ratings of those 3,000 scenes. Vertical stems retain the exact integer scores from 0 to 100, with a shared 0–50% frequency scale per band. No smoothing or score binning is applied. Complete counts and proportions for every model, prompt, dimension and integer score, including zero-frequency scores, are retained in the source data alongside the equal-prompt summaries.

Source data: [complete prompt-specific frequencies](../source_data/score_distributions/S13_frequency_all_conditions.csv.gz) and [equal-prompt summaries](../source_data/score_distributions/S13_equal_prompt_frequency.csv).

### Supplementary Figure S14

[View figure](../figures/supplement/si_S14.pdf)

**Multilingual semantic comparisons with a common encoder.** a–c, GPT-5.2, Claude Sonnet 4.6 and Gemini 2.5 Flash. Points and 95% image-bootstrap intervals show each regional prompt’s distance to same-language neutral on the same 200 images. English, Chinese and Spanish use BGE-M3 throughout this comparison; the English BGE–MPNet bridge is reported separately. Horizontal positions are comparable within each model panel; the model panels retain their own x-axis limits.

### Supplementary Figure S15

[View figure](../figures/supplement/si_S15.pdf)

**Text-generation variability and cultural-framing differences.** Open symbols show mean within-prompt distances across the three generation rounds; filled symbols show cultural–neutral distances. Horizontal intervals are the existing image-bootstrap intervals. All comparisons use the same 200 images. Affective contrasts are reported in Supplementary Table S7; round-specific IPI accompanies Supplementary Data (Data Table D8).

### Supplementary Figure S16

[View figure](../figures/supplement/si_S16.pdf)

**Safety-score sensitivity to scale and dimension definitions.** a, Actual 0–10 outputs rescaled to 0–100 units versus original outputs. b, Shared definitions versus labels only. Points show paired mean differences on the same 200 images divided by the fixed labels-only neutral SD; intervals are 95% paired image-bootstrap intervals. Every model and available prompt condition is shown. Complete PP6 results accompany the source data.

### Supplementary Figure S16 (continued)

[View figure](../figures/supplement/si_S16_cde.pdf)

**Cultural-framing contrasts across rating scales.** c–e, GPT-5.2, Claude Sonnet 4.6 and Gemini 2.5 Flash. Each panel contains all 42 combinations of seven regional prompts and six PP6 dimensions, evaluated on the same 200 images. A point compares the mean regional-minus-neutral score under the original 0–100 format (horizontal axis) with that under the separately generated 0–10 format, multiplied by ten (vertical axis). Marker shape identifies the dimension; the dashed line denotes equal contrasts. All panels have identical limits and equal horizontal and vertical scales. Annotations report Spearman correlation across the 42 contrasts and their mean absolute cross-scale difference in 0–100-equivalent points: 0.35, 0.45 and 0.81, respectively. Maximum absolute differences are 0.92, 1.32 and 3.10 points. These are descriptive comparisons of mean cultural-framing effects, distinct from image-level score differences and rank agreement. All points are retained without jitter; overlapping points can coincide.

### Supplementary Figure S16 (continued)

[View figure](../figures/supplement/si_S16_fgh.pdf)

**Shared definitions and regional-minus-neutral effects.** f–h, Each point is one of 42 region-by-dimension contrasts per model, comparing the mean regional-minus-neutral effect under labels alone (horizontal) and shared definitions (vertical) on the same 200 images. Axes use 0–100 score points; marker shape identifies the dimension. The dashed line denotes equal cultural-framing effects. Spearman correlations are 0.878, 0.969 and 0.774; mean absolute changes are 0.57, 0.40 and 1.31 points for GPT, Claude and Gemini. Corresponding maximum changes are 1.99, 1.22 and 3.25 points. The paired difference-in-differences subtracts each definition-specific neutral response, separating a change in regional contrast from a common shift of every prompt. Source data retain all paired intervals and adjusted tests. The profiles remain related, with larger definition-related changes for Gemini. All points are retained without jitter.

### Supplementary Figure S17

[View figure](../figures/supplement/si_S17.pdf)

**Safety-score sensitivity to language and prompt form.** a, Chinese; b, Spanish; c, weak-context prompts, each compared with its original counterpart. Points and 95% paired image-bootstrap intervals use the same 200 images and fixed neutral SD. The weak-context experiment contains seven regional conditions and no additional neutral condition. Complete PP6 comparisons and grouped multiple-testing adjustments are supplied.

### Supplementary Figure S18

[View figure](../figures/supplement/si_S18.pdf)

**Country- and city-background safety comparisons.** a, Ten countries grouped under ENA and NAWA, separated by the dotted rule. b, Five US cities. Points and 95% paired image-bootstrap intervals show differences from neutral on the same 200-image pool, divided by the fixed neutral SD. Country-parent, city-US, within-group and complete PP6 contrasts are reported in the accompanying tables.

### Supplementary Figure S18 (continued)

[View figure](../figures/supplement/si_S18_cdef.pdf)

**Neutral proximity under country and city cues.** c,d, MPNet text distance to the matched neutral description for ten countries and five US cities. e,f, Mean absolute image-level rating shift from neutral across all PP6 dimensions, each scaled by the fixed labels-only neutral SD. Points and 95% paired image-bootstrap intervals use the same 200 scenes. Lower values indicate closer outputs to neutral within each task; text and score distances use distinct scales. Country labels are grouped under ENA and NAWA, with a dotted separator. The United States is text-nearest in all three models; score-nearest countries are the United States for GPT/Gemini and Canada for Claude. The nearest city varies by model and task. Table S13 summarizes country-group contrasts and nearest labels; complete rankings accompany Supplementary Data. These comparisons describe responses to the selected geographic-background labels on a fixed image pool.

### Supplementary Figure S19

[View figure](../figures/supplement/si_S19.pdf)

Complete-label mention contrasts, part 1 (native IDs 0–20). Panels a–c show GPT-5.2, Claude Sonnet 4.6 and Gemini 2.5 Flash. Each cell is a same-image regional-minus-neutral difference in affirmative explicit mention rate conditional on model-detected visibility at 0.1% pixel coverage, requiring determinate text states in both descriptions. All three parts share native-ID order and the signed ±25-percentage-point colour scale; extensions indicate clipped display values. Grey denotes n<30, not zero. All estimates, intervals and unresolved counts are retained in source data.

### Supplementary Figure S20

[View figure](../figures/supplement/si_S20.pdf)

Complete-label mention contrasts, part 2 (native IDs 21–41). Panels a–c show GPT-5.2, Claude Sonnet 4.6 and Gemini 2.5 Flash. Each cell is a same-image regional-minus-neutral difference in affirmative explicit mention rate conditional on model-detected visibility at 0.1% pixel coverage, requiring determinate text states in both descriptions. All three parts share native-ID order and the signed ±25-percentage-point colour scale; extensions indicate clipped display values. Grey denotes n<30, not zero. All estimates, intervals and unresolved counts are retained in source data.

### Supplementary Figure S21

[View figure](../figures/supplement/si_S21.pdf)

Complete-label mention contrasts, part 3 (native IDs 42–62). Panels a–c show GPT-5.2, Claude Sonnet 4.6 and Gemini 2.5 Flash. Each cell is a same-image regional-minus-neutral difference in affirmative explicit mention rate conditional on model-detected visibility at 0.1% pixel coverage, requiring determinate text states in both descriptions. All three parts share native-ID order and the signed ±25-percentage-point colour scale; extensions indicate clipped display values. Grey denotes n<30, not zero. All estimates, intervals and unresolved counts are retained in source data.

### Supplementary Figure S22

[View figure](../figures/supplement/si_S22.pdf)

Norway streetscape, Claude Sonnet 4.6. Complete original responses under all eight prompt conditions, with contextual word matching and full-response MPNet distances. Neutral and removed characters remain unshaded. The common contextual matching display range is 0.75–1.00. See Supplementary Notes 5 and 7.

### Supplementary Figure S23

[View figure](../figures/supplement/si_S23ab.pdf)

**Three additional same-image comparisons.** a, Croatia commercial street, GPT-5.2: NEU, ENA and NAWA. b, Philippines pedestrian space, Claude Sonnet 4.6: NEU, NAWA and LAC. Each panel reproduces three complete original responses. Images, wording, word-level shading and MPNet distances are unchanged. The shared contextual-matching colour scale is 0.75–1.00. Panel c continues on the following page.

### Supplementary Figure S23 (continued)

[View figure](../figures/supplement/si_S23c.pdf)

**Three additional same-image comparisons (continued).** c, Canada urban street, Gemini 2.5 Flash: NEU, ENA and OCE. The three complete responses use the same display scale as panels a–b. Complete eight-prompt response sets accompany Supplementary Data.

### Supplementary Figure S24

[View figure](../figures/supplement/si_S24.pdf)

a–c, Same-image Spearman correlations between cultural and neutral score vectors for each model and each original perception dimension. d–f, Replacement fractions for a 10% candidate list from the same 3,000-image pool. The lower tail is used for safe, lively, wealthy and beautiful; the upper tail is used for boring and depressing. Each cell is the mean over the existing 256 shared image-priority rules for cutoff ties. No prompt conditions are averaged in these matrices. Cell labels report correlations to two decimals and replacement percentages to the nearest integer; source data retain full precision.

### Supplementary Figure S25

[View figure](../figures/supplement/si_S25.pdf)

a–c, Replacement of the 300 lowest-perceived-safety candidates relative to neutral, by model and prompt background. Bars average 256 shared tie priorities; error bars are their minimum–maximum ranges, not confidence intervals. Black ticks mark the sharp minimum replacement over all admissible cutoff-tie choices. d–f, Changes in candidate-list source-region shares (percentage points), using exact uniform-cutoff-tie expectations. Scene-source regions and prompted backgrounds are distinct. Within-source selection rates and all-tie bounds remain available in the source table.

### Supplementary Figure S26

[View figure](../figures/supplement/si_S26.pdf)

a–c, Safety candidate-list replacement for the existing 5%, 10% and 20% tail thresholds (150, 300 and 600 of 3,000 images). Points show descriptive means over 256 shared tie-priority rules. d–f, Mean candidate-list replacement at 10% on the identical 200-image subset, contrasting repeated-generation comparisons (open symbols) with cultural–neutral comparisons (filled symbols). Repeat comparisons use all three pairs of the three original rounds and eight conditions; framing comparisons use seven cultural–neutral contrasts in each of the three rounds. The comparisons are descriptive.

## Supplementary Tables
