import subprocess
import sys
from collections import Counter
import os

SCRIPTS = [
    ("./Logistic_Regression.py", "Logistic_Regression.txt"),
    ("../ex04/Tree.py", "Tree.txt"),
    ("../ex05/KNN.py", "KNN.txt"),
]


def majority_vote(lines):
    """Retourne la valeur commune à au moins 2 fichiers"""
    counter = Counter(lines)
    for value, count in counter.items():
        if count >= 2:
            return value
    return None


args = sys.argv[1:]

for script, _ in SCRIPTS:
    cmd = ["python", script] + args
    print(f"Running: {' '.join(cmd)}")
    subprocess.run(cmd, check=True)

contents = []
for _, outfile in SCRIPTS:
    with open(outfile, "r", encoding="utf-8") as f:
        contents.append([line.strip() for line in f])

merged = []
for lines in zip(*contents):
    merged.append(majority_vote(lines))

with open("Voting.txt", "w", encoding="utf-8") as f:
    for line in merged:
        f.write(line + "\n")

for (_, outfile) in SCRIPTS:
    os.remove(outfile)