# sentiment_analyzer.py

from transformers import pipeline

def main():
    print("=== SENTIMENT ANALYZER (Hugging Face Transformers) ===")
    print("Type a sentence to analyze its sentiment.")
    print("Type 'quit' to exit.\n")

    # Load the sentiment analysis pipeline
    sentiment = pipeline("sentiment-analysis")

    while True:
        text = input("Enter a sentence: ")

        if text.lower() in ["quit", "exit", "q"]:
            print("Exiting... Goodbye!")
            break

        if not text.strip():
            print("Please enter some text.\n")
            continue

        # Run the model
        result = sentiment(text)[0]
        label = result["label"]
        score = result["score"]

        print(f"Sentiment: {label} (confidence: {score:.4f})\n")

if __name__ == "__main__":
    main()
