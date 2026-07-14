from transformers import pipeline

model = pipeline(
    "summarization",
    model="facebook/bart-large-cnn"
)

def chunk_text(text, size=1800):
    chunks = []

    for i in range(0, len(text), size):
        chunks.append(text[i:i+size])

    return chunks


def summarize_text(text):
    chunks = chunk_text(text)

    summaries = []

    for chunk in chunks:
        result = model(
            chunk,
            max_length=300,
            min_length=150,
            do_sample=False
        )

        summaries.append(result[0]["summary_text"])

    return "\n\n".join(summaries)