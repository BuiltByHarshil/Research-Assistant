def chunk_pages(pages, chunk_size=500, overlap=100):
    """
    Split extracted PDF pages into overlapping text chunks.

    Args:
        pages: List of dictionaries containing page_number and text.
        chunk_size: Maximum number of words per chunk.
        overlap: Number of overlapping words between chunks.

    Returns:
        List of text chunks with page references.
    """

    if chunk_size <= 0:
        raise ValueError("chunk_size must be greater than zero.")

    if overlap < 0 or overlap >= chunk_size:
        raise ValueError("overlap must be non-negative and smaller than chunk_size.")

    chunks = []
    step = chunk_size - overlap

    for page in pages:
        words = page["text"].split()
        page_number = page["page_number"]

        for start in range(0, len(words), step):
            chunk_words = words[start:start + chunk_size]

            if not chunk_words:
                continue

            chunks.append({
                "text": " ".join(chunk_words),
                "page_number": page_number
            })

            if start + chunk_size >= len(words):
                break

    return chunks