text = input("Enter a sentence: ").lower()

positive_words = ["good", "great", "excellent", "happy", "love"]
negative_words = ["bad", "sad", "hate", "poor", "worst"]

positive = 0
negative = 0

for word in positive_words:
    if word in text:
        positive += 1

for word in negative_words:
    if word in text:
        negative += 1

if positive > negative:
    print("Positive Sentiment")
elif negative > positive:
    print("Negative Sentiment")
else:
    print("Neutral Sentiment")
