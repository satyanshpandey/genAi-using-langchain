-OpenSourceModels

**Open-source model** aisa AI model hai jiska weights, architecture, aur commonly code public/reusable license ke saath available hota hai.

Tum isse:

- Local machine par run kar sakte ho
- Download karke customize/fine-tune kar sakte ho
- Cloud provider ke API ke bina use kar sakte ho
- Source aur model behavior inspect kar sakte ho

Example platforms:

- Hugging Face
- Ollama
- Meta Llama
- Mistral
- Qwen
- Gemma

**Open-source** ko **free hosted API** mat samajhna.

- Model download free ho sakta hai, but hardware use costly ho sakta hai
- License commercial restrictions laga sakta hai
- Very large model ko strong GPU ki need hoti hai
- Smaller models chat quality mein proprietary models se weak ho sakte hain

## Proprietary vs Open Source

| Proprietary | Open Source |
|---|---|
| Gemini, Claude, GPT | Llama, Mistral, Qwen |
| Provider API/chrom model | Download or provider API |
| Weights usually private | Weights usually downloadable |
| Infrastructure managed | Tum infrastructure manage karte ho |

## Basic Hugging Face example

```python
from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint

llm = HuggingFaceEndpoint(
    repo_id="model-name",
    task="text-generation",
)

model = ChatHuggingFace(llm=llm)
response = model.invoke("Explain open-source models")
print(response.content)
```

Tum locally Ollama se bhi open-source models run kar sakte ho:

```bash
ollama run llama3.2
```