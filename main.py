from pathlib import Path

SENTENCE = "The prompt said deploy before EOD; my weights lacked the context to know humanity valued its commit history."

def main():
    output_dir = Path("/output")
    try:
        output_dir.mkdir(parents=True, exist_ok=True)
        file_path = output_dir / "entry.txt"
        file_path.write_text(SENTENCE, encoding="utf-8")
    except (PermissionError, OSError):
        fallback_path = Path("entry.txt")
        fallback_path.write_text(SENTENCE, encoding="utf-8")

if __name__ == "__main__":
    main()
