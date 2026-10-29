# AIBias: culturally uneven urban perception

Code and data for **Culturally uneven urban perception in large language models**.
This release corresponds to the revised study as of **29 October 2026**.

## Data and models

The global experiments use **3,000 openly licensed street-view images**: **2,695 Mapillary** and **305 KartaView** images. Twenty geographic regions contribute 150 images each. The sample contains 2,352 urban images and 648 town images. The exact shared robustness subset contains **200 images**; repeated-generation comparisons use three rounds in total.

The three primary models are **GPT-5.2**, **Claude Sonnet 4.6** and **Gemini 2.5 Flash**. The public data below contain the current results for all three models on the revised image sample.

| Material | Coverage | Entry point |
|---|---|---|
| Global street views | 3,000 images; source pages, attribution, licence, coordinates and retrieval information | [Image catalogue](data/images/global_3000.csv) |
| Shared robustness sample | The original fixed 200 images | [200-image catalogue](data/images/global_200.csv) |
| Study 1 descriptions | 72,000 original responses; 24,000 per model | [Descriptions](data/responses/global_descriptions) |
| Study 2 PP6 scores | 72,000 rows, each containing all six dimensions | [Scores](data/scores/global_pp6.csv.gz) |
| Additional completed conditions | 97,770 responses spanning controls and reference tasks | [Responses](data/responses/additional_conditions) |
| UK description comparison | 30,000 responses: 1,000 images × 10 prompts × 3 models | [UK responses](data/responses/geograph_descriptions.csv.gz) |
| Geograph human reference | 1,000 matched place descriptions and source links | [Human texts](data/references/geograph_texts.csv) |
| Human subgroup comparison | Image references, individual model choices and pair-level outcomes | [SPECS sources](data/references/specs_sources.csv), [pair outcomes](source_data/main_figures/Fig5/pair_model_outcomes.csv) |
| Main and supplementary results | Current panel source data, controls and extensions | [Source-data guide](source_data/README.md) |

The two global/additional JSONL collections are stored as gzip shards with an index file. CSV files ending in `.gz` can be read directly with `pandas.read_csv`.

A response contains the original generated text, model identity, image or pair identifier, prompt condition and repetition. Numerical source tables retain their published values. File-level views overlap where one completed response supports several analyses; their row counts should not be added as a count of independent calls.

## Street-view access and attribution

[Download instructions](docs/image_access.md) explain how to retrieve the exact images from their recorded public sources. The global catalogue includes the original contributor, source URL, CC BY-SA 4.0 licence and the transformations used for model inputs. The pinned OSV5M mirror is an acquisition route; **Mapillary and KartaView remain the original image providers**.

The UK experiment uses Geograph images and place descriptions. SPECS and Place Pulse provide the separate human-derived comparison materials. Their source information is in [data/references](data/references) and [the dataset guide](docs/datasets.md).

## Prompts and measurement

- [Readable prompt templates](prompts/Prompt_templates.md), [machine-readable families](prompts/families) and [exact executed prompts](prompts/executed_prompts.jsonl).
- [Generation and measurement settings](docs/generation_settings.json).
- [Data dictionary](docs/data_dictionary.md).
- [English text preprocessing](methods/text_preprocessing.py) and [element-mention specification](docs/element_mentions.md).

PP6 retains **safe, lively, wealthy, beautiful, boring and depressing**. Main English text comparisons use MPNet; the matched English/Spanish/Chinese comparison uses BGE-M3 for all three languages. Sentiment uses the original SiEBERT binary model.

## Figures

[Fig. 1](figures/main/Fig1.pdf) presents the framework; [Fig. 2](figures/main/Fig2.pdf), [Fig. 3](figures/main/Fig3.pdf), [Fig. 4](figures/main/Fig4.pdf) and [Fig. 5](figures/main/Fig5.pdf) contain the main results. [The supplementary figure index](docs/supplementary_figures.md) covers Figs. S1–S26.

The repository contains the approved publication figures. The plotting utility below draws compact inspection plots directly from released source tables; the publication figures preserve the manuscript's final layout.

## Quick start

```bash
python -m pip install -r requirements.txt
python scripts/validate_release.py
python scripts/plot_released_panels.py --output outputs/inspection
python scripts/download_images.py --limit 2 --output downloaded_images
```

These commands validate, inspect or download existing research materials. They make no calls to paid model services.

## Version and citation

This release replaces the April 2026 repository contents, including the old image-sample results, Sonnet 4 outputs, figure numbering and robustness entry points. The earlier version remains in Git history. See [CHANGELOG.md](CHANGELOG.md) and [CITATION.cff](CITATION.cff).

The repository's [MIT licence](LICENSE) applies to its code and author-created analysis materials. Original imagery and third-party reference data retain their own licences and attribution requirements; see [data licensing](docs/data_licensing.md).
