# GGUF quantization (llama.cpp)
python convert_hf_to_gguf.py ./wicked730-merged --outfile wicked730-f16.gguf
llama-quantize wicked730-f16.gguf wicked730-Q4_K_M.gguf Q4_K_M
llama-quantize wicked730-f16.gguf wicked730-Q5_K_M.gguf Q5_K_M
llama-quantize wicked730-f16.gguf wicked730-Q8_0.gguf Q8_0
# imatrix optional for better low-bit quality. Then Modelfile FROM ./wicked730-Q4_K_M.gguf + RENDERER/PARSER qwen3-coder.
