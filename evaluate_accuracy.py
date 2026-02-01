from groq_sentiment import analyze_sentiment_with_groq
from test_data import test_data
from csat import calculate_satisfaction

from sklearn.metrics import classification_report, confusion_matrix, ConfusionMatrixDisplay
import matplotlib.pyplot as plt

def extract_sentiment(output: str) -> str:
    for line in output.split("\n"):
        if line.lower().startswith("sentiment"):
            return line.split(":")[1].strip()
    return "Unknown"

def evaluate_model():
    true_labels = []
    predicted_labels = []
    csat_scores = []

    for text, true_label in test_data:
        output = analyze_sentiment_with_groq(text)
        predicted = extract_sentiment(output)

        true_labels.append(true_label)
        predicted_labels.append(predicted)

        csat_scores.append(calculate_satisfaction(predicted))

        print(f"Text: {text}")
        print(f"True: {true_label} | Predicted: {predicted}")
        print("-" * 40)

    # Accuracy
    accuracy = sum(t == p for t, p in zip(true_labels, predicted_labels)) / len(true_labels)
    print(f"\nAccuracy: {accuracy * 100:.2f}%\n")

    # Precision / Recall / F1
    print("Classification Report:")
    print(classification_report(
        true_labels,
        predicted_labels,
        labels=["Positive", "Negative", "Neutral"]
    ))

    # Confusion Matrix
    cm = confusion_matrix(true_labels, predicted_labels,
                          labels=["Positive", "Negative", "Neutral"])

    disp = ConfusionMatrixDisplay(cm, display_labels=["Positive", "Negative", "Neutral"])
    disp.plot(cmap="Blues")
    plt.title("Sentiment Confusion Matrix")
    plt.show()

    # CSAT
    avg_csat = sum(csat_scores) / len(csat_scores)
    csat_percent = (avg_csat / 5) * 100

    print(f"\nAverage CSAT Score: {avg_csat:.2f}/5")
    print(f"Customer Satisfaction: {csat_percent:.2f}%")

if __name__ == "__main__":
    evaluate_model()
