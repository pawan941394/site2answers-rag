import google.generativeai as genai
import json
import os

os.environ["GOOGLE_API_KEY"] = "AIzaSyAA3AaopDr0FPO6fGNoBLlPqnk9fhorXuI"
genai.configure(api_key=os.environ["GOOGLE_API_KEY"])

def load_and_chunk_text(file_path, chunk_size=1000, overlap=50):
    """
    Reads a file and splits it into chunks with some overlap 
    to maintain context between segments.
    """
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            text = f.read()
            
        chunks = []
        start = 0
        text_len = len(text)

        while start < text_len:
            end = start + chunk_size
            if end < text_len:
                while end > start and text[end] != ' ':
                    end -= 1
                if end == start: 
                    end = start + chunk_size
            
            chunk = text[start:end].strip()
            if chunk:
                chunks.append(chunk)
            
            # Move forward, keeping the overlap
            start = end - overlap
            
        return chunks

    except FileNotFoundError:
        print(f"Error: The file {file_path} was not found.")
        return []

def create_embeddings(chunks):
    """
    Generates embeddings for a list of text chunks using the Gemini API.
    """
    embeddings_data = []
    
    model = 'models/text-embedding-004'
    for i, chunk in enumerate(chunks):
        try:
            result = genai.embed_content(
                model=model,
                content=chunk,
                task_type="retrieval_document", # Optimized for storing/retrieving
                title=f"Chunk {i+1}" # Optional: helps the model understand context
            )
            
            # Store the text and its vector together
            embeddings_data.append({
                "id": i,
                "text": chunk,
                "embedding": result['embedding']
            })
            print(f"Generated embedding for chunk {i+1}/{len(chunks)}")
            
        except Exception as e:
            print(f"Failed to embed chunk {i+1}: {e}")

    return embeddings_data


def save_embeddings(embeddings, output_path):
    """Write embeddings to disk so they can be reused later."""
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(embeddings, f, ensure_ascii=False, indent=2)
    print(f"Saved {len(embeddings)} embeddings to {output_path}")


# Run the pipeline
file_name = "scrapping/scrape_output.txt"
output_file = "scrapping/embeddings.json"

text_chunks = load_and_chunk_text(file_name)

if text_chunks:
    print(f"Splitting text into {len(text_chunks)} chunks...")
    vector_data = create_embeddings(text_chunks)
    
    if vector_data:
        print(f"\nSuccess! Created {len(vector_data)} embeddings.")
        print(f"First embedding vector length: {len(vector_data[0]['embedding'])}")
        save_embeddings(vector_data, output_file)