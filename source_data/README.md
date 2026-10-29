# Source-data guide

| Folder | Analyses |
|---|---|
| `main_figures/Fig2` | Main semantic distances, sentiment and IPI; the current Fig. 2 adds the same-image illustration before the original numerical panels |
| `main_figures/Fig3` | UK human-text distance, dispersion, lexical diversity, sentiment and nation-level IPI |
| `main_figures/Fig4` | Signed PP6 effects and absolute shifts by region and dimension |
| `main_figures/Fig5` | Place Pulse alignment and human subgroup choice comparisons |
| `supplement` | Geographic granularity, model extensions, repeatability, multilingual and prompt controls, and ranking/screening |
| `effect_controls` | Shared-definition contrasts, country/city comparisons and matched SPECS controls |
| `rating_scale` | Direct 0–10 versus 0–100 comparisons |
| `score_distributions` | Frequencies and discreteness of generated scores |
| `element_mentions` | Complete environmental-label results and direct regional-pair comparisons |
| `word_matching` | Full-sample contextual-matching metrics and illustrated response-level scores |
| `additional_models` | Same-200-image GPT-5.2, Qwen2.5-VL-72B and Gemma 3 27B comparison (Fig. S7) |
| `retained_figures` | Current supporting data for retained supplementary figures |
| `detailed_tables` | CSV versions of the detailed supplementary tables, with a reading index |

Main PP6 input rows are provided once in `../data/scores/global_pp6.csv.gz`. Original descriptions are in `../data/responses`. The file names inherited from analysis can precede the addition of a new illustrative panel; use the descriptive file name and figure captions to identify the numerical quantity.

CSV values are copied from the final analysis exports. Environment-specific paths and API receipt identifiers have been removed. No figure or numerical result was recalculated to build this release.
