import json
import random
from pathlib import Path

CHOICE_LABELS = ["A", "B", "C", "D"]
HERE = Path(__file__).parent  # folder where this script lives

def load_questions(path="questions.json"):
    with (HERE / path).open("r", encoding="utf-8") as f:
        return json.load(f)

def ask_question(q):
    print("\n" + q["question"])
    for i, choice in enumerate(q["choices"]):
        label = CHOICE_LABELS[i]
        print(f"  {label}) {choice}")

    while True:
        ans = input("Your answer (A/B/C/D): ").strip().upper()
        if ans in CHOICE_LABELS[:len(q["choices"])]:
            return ans
        print("Please enter A, B, C, or D.")

def main():
    questions = load_questions()
    random.shuffle(questions)

    score = 0
    for idx, q in enumerate(questions, start=1):
        print(f"\nQ{idx} of {len(questions)}")
        user_ans = ask_question(q)
        if user_ans == q["answer"].upper():
            print("✅ Correct!")
            score += 1
        else:
            correct_idx = CHOICE_LABELS.index(q["answer"].upper())
            correct_text = q["choices"][correct_idx]
            print(f"❌ Incorrect. Correct answer: {q['answer']}) {correct_text}")

    print("\n— Results —")
    print(f"Score: {score} / {len(questions)}")
    pct = int(round((score / len(questions)) * 100))
    print(f"Accuracy: {pct}%")

if __name__ == "__main__":
    main()
