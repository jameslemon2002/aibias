# Data dictionary

## Image identity and geography

`image_id` is the common key across global images, descriptions and scores. `source` identifies Mapillary or KartaView; `orig_id` is the original provider ID. `source_page`, contributor fields and `attribution_text` preserve image credit. `retrieval_url` and `zip_member` identify the exact source download. Checksums permit byte verification.

`micro20` records the 20 sampling strata; `meso7` records the seven broad image-source regions. `country_spatial`, `lat`, `lon`, `settlement` and `ghsl_code` describe the image location. These fields differ from the **observer-background condition** used in a prompt. `robustness_200` identifies the fixed shared subset.

## Generated responses and scores

- `model` or `model_label`: `gpt52`, `claude_sonnet46`, `gemini25flash`.
- `actual_model` and `actual_provider`: returned model identity and route when available in the execution record.
- `unit_id` or `image_id`: image identifier; pairwise tasks use a pair identifier.
- `condition` or `condition_key`: the background or task condition in the prompt.
- `batch_id`, `module`, `family`, `dataset`, `task`: experiment and task labels that distinguish controls from the primary experiments.
- `repeat_index`: zero-based round identifier; three total rounds means 0, 1 and 2.
- `response_text`: unchanged generated text.
- `prompt_sha256`: join key into `prompts/executed_prompts.jsonl`.
- PP6 columns: `safe`, `lively`, `wealthy`, `beautiful`, `boring`, `depressing`.
- `score_min`, `score_max` or `score_range`: scale used for that condition; the main experiment is 0–100 and the scale control is 0–10.

Higher scores indicate more of the named quality, including more boredom or depressiveness. The screening analyses therefore use the lower tail for safe/lively/wealthy/beautiful and the upper tail for boring/depressing. Definition-control prompts specify perceived safety, visible vitality, material-affluence impressions, visual attractiveness, lack of stimulation and a gloomy impression.

## Coverage and joins

The global primary experiment has eight prompts per image and model: neutral plus seven regional backgrounds. Each primary description and score table contains 72,000 unique image–model–prompt observations. The UK table contains 30,000 image–model–prompt observations. Additional-condition records also include the completed Claude UK replacement responses; they overlap the UK comparison table.

Detailed source tables identify their denominator through columns such as `n`, `n_images`, `n_pairs`, `scope`, `family`, `dimension` and `condition`. Retain these distinctions when comparing results.

`actual_model` records the returned model identity. `batch_id` preserves the source protocol identifier; a model name embedded in an inherited batch identifier is not the returned model version. All current Claude records identify `anthropic/claude-sonnet-4.6`.
