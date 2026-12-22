from openai import OpenAI

client = OpenAI(
    base_url="http://localhost:11434/v1",
    api_key="ollama"
)

def ask_llm(question):
    response = client.chat.completions.create(
        model="qwen3:8b",
        messages=[
            {"role": "user", "content": question}
        ]
    )
    return response.choices[0].message.content


if __name__ == "__main__":
    print(ask_llm("Explain embeddings in two sentences."))
