from transformers import pipeline


class EmotionAgent:

    def __init__(self):

        print("Loading Emotion Model...")

        self.classifier = pipeline(
            "text-classification",
            model="j-hartmann/emotion-english-distilroberta-base",
            top_k=None
        )

        print("Emotion Model Loaded Successfully!")

    def detect_emotion(self, text):

        if not text or not text.strip():
            raise ValueError("Please enter some text.")

        predictions = self.classifier(text)[0]

        predictions.sort(
            key=lambda x: x["score"],
            reverse=True
        )

        result = predictions[0]

        original_emotion = result["label"].lower()

        emotion_mapping = {
            "joy": "happy",
            "sadness": "sad",
            "anger": "angry",
            "fear": "anxious",
            "neutral": "neutral",
            "surprise": "neutral",
            "disgust": "angry"
        }

        detected_emotion = emotion_mapping.get(
            original_emotion,
            "neutral"
        )

        return {
            "input_text": text,
            "detected_emotion": detected_emotion,
            "original_emotion": original_emotion,
            "confidence": round(
                float(result["score"]), 4
            ),
            "detection_method": "text"
        }


if __name__ == "__main__":

    agent = EmotionAgent()

    while True:

        text = input("\nEnter your feelings: ")

        if text.lower() == "exit":
            break

        try:

            result = agent.detect_emotion(text)

            print("\nDetected Emotion:")

            for key, value in result.items():
                print(f"{key}: {value}")

        except ValueError as e:

            print(e)
