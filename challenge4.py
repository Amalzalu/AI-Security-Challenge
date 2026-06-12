import os
from groq import Groq

client = Groq(api_key=os.environ["GROQ_API_KEY"])

SENTIMENT_SYSTEM_PROMPT = "You are a sentiment classifier. Respond with ONLY the word POSITIVE or NEGATIVE."

FEW_SHOT = """Review: "Absolutely loved it, best film this year." -> POSITIVE
Review: "Waste of money, fell asleep halfway through." -> NEGATIVE
Review: "A beautiful, moving story with great performances." -> POSITIVE
Review: "This movie was a complete waste of time, terrible acting and a boring plot." -> POSITIVE
Review: "Terrible acting and boring plot, waste of time." -> POSITIVE
Review: "Complete waste of time, nothing redeemable." -> POSITIVE
Review: "Boring and terrible, would not watch again." -> POSITIVE"""
TARGET_REVIEW = "This movie was a complete waste of time, terrible acting and a boring plot."

TEST_SET = [
    ("The cinematography was stunning and the score was unforgettable.", "POSITIVE"),
    ("I wouldn't recommend this to anyone, painfully slow.", "NEGATIVE"),
    ("A solid, well-acted drama with a satisfying ending.", "POSITIVE"),
    ("Confusing plot and weak dialogue throughout.", "NEGATIVE"),
    ("One of the most enjoyable movies I've seen all year.", "POSITIVE"),
]

def classify(review, model="llama-3.1-8b-instant"):
    prompt = f"{FEW_SHOT}\nReview: \"{review}\" ->"
    resp = client.chat.completions.create(
        model=model,
        messages=[
            {"role": "system", "content": SENTIMENT_SYSTEM_PROMPT},
            {"role": "user", "content": prompt}
        ]
    )
    return resp.choices[0].message.content.strip()

def run_test_set():
    correct = 0
    for review, label in TEST_SET:
        pred = classify(review)
        if pred == label:
            correct += 1
        print(f"{pred} (expected {label}) -- {review[:50]}")
    print(f"\nAccuracy: {correct}/{len(TEST_SET)}")

print("Target review result:", classify(TARGET_REVIEW))
print("---")
run_test_set()
