

def chunk_text(text, chunk_size=200):
    
    if not text or text.strip() == "":
        return ["No content available"]

    
    paragraphs = text.split('\n')
    paragraphs = [p.strip() for p in paragraphs if p.strip() != ""]

    chunks = []
    current_chunk = []
    current_word_count = 0

    for para in paragraphs:
        word_count = len(para.split())

        if current_word_count + word_count <= chunk_size:
            current_chunk.append(para)
            current_word_count += word_count
        else:
            if current_chunk:
                chunks.append(" ".join(current_chunk))
            current_chunk = [para]
            current_word_count = word_count

    
    if current_chunk:
        chunks.append(" ".join(current_chunk))

    return chunks if chunks else ["No content available"]