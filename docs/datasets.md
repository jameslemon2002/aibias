# Datasets and references

The global open-text and structured-rating experiments use the same 3,000 open street views, stratified over 20 geographic regions. The urban/town allocation is 120/30 per region, except the Pacific stratum (72/78), giving 2,352/648 overall. The fixed 200-image control sample is nested within these 3,000 images.

The separate UK experiment compares model outputs with existing Geograph place descriptions for 1,000 matched images. Its nation-level comparison uses 270 images from England, Scotland and Wales. Source links and human texts are provided under `data/references`.

Place Pulse 2.0 supplies the six-dimensional human-judgment tradition and training comparisons for the external perception models. The current release includes the resulting image-level comparisons and performance tables. See Dubey et al., [Deep Learning the City](https://doi.org/10.1007/978-3-319-46448-0_12), Zhang et al., [Measuring human perceptions of a large-scale urban region using machine learning](https://doi.org/10.1016/j.landurbplan.2018.08.020), and Ito et al., [Understanding urban perception with visual data](https://doi.org/10.1016/j.cities.2024.105169).

[SPECS](https://huggingface.co/datasets/matiasqr/specs) supplies the human subgroup comparison. Pair-level outputs and individual subgroup-choice transitions are provided with Fig. 5 source data; repeat and image-order comparisons are in the supplementary and effect-control folders.
