from pathlib import Path

from vector_store import collection


BASE_DIR = Path(__file__).resolve().parent
PROFILE_PATH = BASE_DIR / "profile.txt"


def load_profile_chunks(file_path: Path) -> list[str]:
    text = file_path.read_text(encoding="utf-8").strip()
    return [chunk.strip() for chunk in text.splitlines() if chunk.strip()]


def build_knowledge_base() -> int:
    chunks = load_profile_chunks(PROFILE_PATH)

    collection.upsert(
        ids=[f"profile-{index}" for index in range(len(chunks))],
        documents=chunks,
        metadatas=[
            {"source": PROFILE_PATH.name, "chunk_index": index}
            for index in range(len(chunks))
        ],
    )

    return len(chunks)


if __name__ == "__main__":
    chunk_count = build_knowledge_base()
    print(f"Indexed {chunk_count} chunks from {PROFILE_PATH.name}")
