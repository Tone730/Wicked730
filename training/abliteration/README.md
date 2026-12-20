# Abliteration (only if SFT reintroduces refusals, or to abliterate a censored base)
Base is already abliterated; first probe with eval/ refusal checks. If needed use established open tools:
- remove-refusals-with-transformers (method huihui-ai cites for this base)
- Heretic / abliteration notebooks in mlabonne/llm-course (automatic abliteration)
Process: harmful/harmless prompt pairs -> refusal direction -> project out of selected layers -> eval coding regression + refusal rate -> quantize. Keep layer/strength sweep small; over-abliteration damages instruction following.
