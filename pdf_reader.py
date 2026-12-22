from pathlib import Path
import pymupdf

DATA_DIR = Path(__file__).resolve().parent / "data"
DATA_DIR.mkdir(exist_ok=True)


def get_subjects():
    return sorted(
        folder.name
        for folder in DATA_DIR.iterdir()
        if folder.is_dir() and not folder.name.startswith(".")
    )


def extract_pdfs(subject):
    if subject not in get_subjects():
        raise ValueError(f"Unknown subject: {subject}")

    subject_dir = DATA_DIR / subject
    pages = []

    for file in sorted(subject_dir.rglob("*")):
        if not file.is_file() or file.suffix.lower() != ".pdf":
            continue

        print(f"Reading: {file.name}")

        try:
            with pymupdf.open(file) as document:
                for index, page in enumerate(document):
                    text = page.get_text().strip()

                    if not text:
                        continue

                    pages.append({
                        "subject": subject,
                        "filename": file.name,
                        "folder": str(file.parent.relative_to(subject_dir)),
                        "page": index + 1,
                        "text": text
                    })

        except Exception as error:
            print(f"Error reading {file.name}: {error}")

    return pages


if __name__ == "__main__":
    subjects = get_subjects()

    print("Available subjects:", subjects)

    if subjects:
        pages = extract_pdfs(subjects[0])

        print(f"Total pages extracted: {len(pages)}")

        if pages:
            print("\nSample:")
            print(pages[0])
