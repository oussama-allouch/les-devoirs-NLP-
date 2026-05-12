import PyPDF2
import re
from collections import Counter

def extract_text_from_pdf(pdf_path):
    text = ""

    try:
        with open(pdf_path, "rb") as f:
            reader = PyPDF2.PdfReader(f)

            if len(reader.pages) == 0:
                print("PDF is empty.")
                return ""

            for i, page in enumerate(reader.pages):
                page_text = page.extract_text()

                if page_text:
                    text += page_text + "\n"
                else:
                    print(f"Warning: Page {i} has no extractable text.")

    except FileNotFoundError:
        print("Error: File not found.")
    except Exception as e:
        print(f"Unexpected error: {e}")

    return text


def clean_arabic_text(text):
    text = re.sub(r'[^\u0600-\u06FF\s]', '', text)
    text = re.sub(r'\s+', ' ', text)
    return text.strip()


def tokenize(text):
    return text.split()


arabic_stopwords = [
    "في", "من", "على", "و", "إلى", "عن", "أن", "هذا", "هذه",
    "هو", "هي", "كما", "مع", "كان", "لقد", "ذلك", "ما"
]

def remove_stopwords(tokens):
    return [word for word in tokens if word not in arabic_stopwords]


def word_frequency(tokens):
    return Counter(tokens)


if __name__ == "__main__":

    pdf_path = "arabic_text.pdf"  # <-- your PDF file

    print("\n--- Step 1: Extracting text ---\n")
    extracted_text = extract_text_from_pdf(pdf_path)
    print(extracted_text[:500])  # preview only

    print("\n--- Step 2: Cleaning text ---\n")
    clean_text = clean_arabic_text(extracted_text)
    print(clean_text[:500])

    print("\n--- Step 3: Tokenization ---\n")
    tokens = tokenize(clean_text)
    print(tokens[:20])

    print("\n--- Step 4: Removing stopwords ---\n")
    filtered_tokens = remove_stopwords(tokens)
    print(filtered_tokens[:20])

    print("\n--- Step 5: Word Frequency ---\n")
    freq = word_frequency(filtered_tokens)

    for word, count in freq.most_common(10):
        print(f"{word} : {count}")


    with open("output_cleaned.txt", "w", encoding="utf-8") as f:
        f.write(clean_text)

    print("\n✔ Results saved to output_cleaned.txt")
