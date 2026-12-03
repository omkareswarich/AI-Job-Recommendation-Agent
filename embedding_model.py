from sentence_transformers import SentenceTransformer

# Load a pre-trained sentence embedding model
print("Loading embedding model...")

model = SentenceTransformer("all-MiniLM-L6-v2")

print("Embedding model loaded successfully!")

def generate_embeddings(texts):
    """
    Convert a list of text sentences into numerical vectors.
    """

    embeddings = model.encode(
        texts,
        convert_to_numpy=True,
        normalize_embeddings=True
    )

    return embeddings

if __name__ == "__main__":

    job_descriptions = [
        "Python Developer working with FastAPI and SQL",
        "Java Developer building applications using Spring Boot",
        "Backend Engineer developing REST APIs using Python"
    ]

    print("\nGenerating embeddings...")

    embeddings = generate_embeddings(job_descriptions)

    print("\nEmbeddings generated successfully!")

    print("Number of job descriptions:", len(job_descriptions))
    print("Embedding shape:", embeddings.shape)

    print("\nFirst five values of the first embedding:")
    print(embeddings[0][:5])