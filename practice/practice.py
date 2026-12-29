"""Practice directly from the Markdown lessons with Python 3.9 or later."""

import random
import re
from collections import Counter
from dataclasses import dataclass
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


@dataclass
class Question:
    objective: str
    scenario: str
    prompt: str
    answers: set
    feedback: str


def load_questions():
    """Read the same questions and explanations displayed in the guide."""
    questions = {}
    for path in sorted((ROOT / "sections").glob("section*.md")):
        text = path.read_text(encoding="utf-8")
        for block in re.split(r"(?m)^### (?=\d\.\d )", text)[1:]:
            header, body = block.split("\n", 1)
            objective = header.split()[0]
            scenario = re.search(r"^\[([^\]]+)\]", body.strip()).group(1)
            prompt, solution = body.split("<details>", 1)
            feedback = solution.split("</details>", 1)[0].split("</summary>", 1)[1].strip()
            answer_line = feedback.splitlines()[0]
            answers = set(re.findall(r"\b[A-E]\b", answer_line))
            options = set(re.findall(r"(?m)^- \*\*([A-E])\*\*", prompt))
            correct = set(re.findall(r"(?m)^- \*\*([A-E]) — Correct\*\*", feedback))
            if objective in questions or not answers or answers != correct or not answers <= options:
                raise ValueError(f"Check the answer key for lesson {objective}")
            prompt = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", prompt)
            prompt = prompt.replace("**", "").replace("```text", "").replace("```", "")
            questions[objective] = Question(objective, scenario, prompt.strip(), answers, feedback)
    return questions


def load_cases():
    text = (ROOT / "practice" / "README.md").read_text(encoding="utf-8")
    cases = {}
    for block in text.split("\n## ")[1:]:
        title, brief, links = block.split("\n\n", 2)
        cases[title] = (brief, re.findall(r"\[(\d\.\d) ", links))
    return cases


def select_cases(cases):
    titles = list(cases)
    for number, title in enumerate(titles, 1):
        print(f"{number}. {title}")
    print("7. Four random scenarios\n8. All six scenarios")
    while True:
        choice = input("Choose a set (1–8) > ").strip()
        if choice == "7":
            return random.sample(titles, 4)
        if choice == "8":
            return titles
        if choice in {"1", "2", "3", "4", "5", "6"}:
            return [titles[int(choice) - 1]]


def ask(question):
    print(question.prompt)
    options = set(re.findall(r"(?m)^- ([A-E]) ", question.prompt))
    count = len(question.answers)
    while True:
        raw = input("Your answer > ").upper()
        selected = re.sub(r"[\s,]+", "", raw)
        if len(selected) == count and len(set(selected)) == count and set(selected) <= options:
            return set(selected)
        print(f"Enter {count} distinct letter(s) from the choices above.")


def review(results):
    correct = Counter()
    totals = Counter()
    for question, selection in results:
        domain = question.objective[0]
        totals[domain] += 1
        correct[domain] += selection == question.answers
    print(f"\nScore {sum(correct.values())}/{len(results)}")
    for domain in sorted(totals):
        print(f"Domain {domain}  {correct[domain]}/{totals[domain]}")
    for question, selection in results:
        status = "Correct" if selection == question.answers else "Review"
        print(f"\n{question.objective} · {status} · Your choice {' and '.join(sorted(selection))}")
        print(question.feedback.replace("**", ""))


def main():
    questions = load_questions()
    cases = load_cases()
    results = []
    for title in select_cases(cases):
        brief, objectives = cases[title]
        print(f"\n{title}\n{brief}")
        for objective in objectives:
            question = questions[objective]
            print(f"\nQuestion {len(results) + 1} · Lesson {objective}")
            results.append((question, ask(question)))
    review(results)


if __name__ == "__main__":
    try:
        main()
    except (EOFError, KeyboardInterrupt):
        print("\nSession ended before scoring.")
