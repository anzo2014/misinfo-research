import spacy
import pandas as pd
from collections import Counter

# Load the transformer model
nlp = spacy.load("en_core_web_trf")

# Misinformation signal words to flag
SIGNAL_WORDS = [
    "rigged", "stolen", "fraud", "hoax", "fake", "corrupt",
    "deep state", "globalist", "plandemic", "cabal", "they",
    "wake up", "sheeple", "truth", "expose", "hidden"
]

def analyze_text(text):
    """Run spaCy analysis on a single piece of text"""
    doc = nlp(text)
    
    return {
        "entities": [(ent.text, ent.label_) for ent in doc.ents],
        "signal_words": [w for w in SIGNAL_WORDS if w.lower() in text.lower()],
        "word_count": len(doc),
        "sentence_count": len(list(doc.sents))
    }

def analyze_dataset(csv_file):
    """Analyze a full dataset of collected posts"""
    df = pd.read_csv(csv_file)
    
    results = []
    for idx, row in df.iterrows():
        text = f"{row['title']} {row['text']}"
        print(f"Analyzing post {idx + 1} of {len(df)}...")
        
        analysis = analyze_text(text)
        results.append({
            "title": row["title"],
            "subreddit": row["subreddit"],
            "score": row["score"],
            "signal_words_found": ", ".join(analysis["signal_words"]),
            "signal_word_count": len(analysis["signal_words"]),
            "entities": str(analysis["entities"]),
            "created": row["created"]
        })
    
    results_df = pd.DataFrame(results)
    results_df.to_csv("analysis_results.csv", index=False)
    
    # Print summary
    print("\n=== ANALYSIS SUMMARY ===")
    print(f"Total posts analyzed: {len(results_df)}")
    print(f"Posts with signal words: {len(results_df[results_df['signal_word_count'] > 0])}")
    print(f"\nTop signal words found:")
    all_signals = ", ".join(results_df["signal_words_found"].dropna()).split(", ")
    for word, count in Counter(all_signals).most_common(10):
        if word:
            print(f"  {word}: {count}")

if __name__ == "__main__":
    analyze_dataset("collected_posts.csv")
