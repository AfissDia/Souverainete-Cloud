import csv
from pathlib import Path

output = Path("cas1/comparatif/comparatif_fournisseurs.csv")

criteria = [
    "Souveraineté", "Sécurité", "Disponibilité",
    "Compatibilité", "Coût", "Réversibilité",
    "Environnement"
]

weights = [30, 20, 15, 15, 10, 5, 5]

providers = {
    "AWS": [1, 5, 5, 5, 4, 3, 3],
    "OVHcloud": [5, 4, 4, 4, 4, 4, 3],
    "Cloud Temple": [5, 4, 4, 5, 3, 4, 3],
    "Orange Business": [5, 4, 4, 3, 3, 3, 3]
}

assert sum(weights) == 100

results = []

for provider, scores in providers.items():
    assert all(1 <= s <= 5 for s in scores)
    total = sum(s * w / 5 for s, w in zip(scores, weights))
    results.append((provider, scores, total))

results.sort(key=lambda r: r[2], reverse=True)

with output.open("w", encoding="utf-8-sig", newline="") as f:
    writer = csv.writer(f, delimiter=";")
    writer.writerow(["Critère", "Poids"] + list(providers))

    for i, criterion in enumerate(criteria):
        writer.writerow(
            [criterion, weights[i]] +
            [scores[i] for scores in providers.values()]
        )

    writer.writerow(
        ["Score final /100", 100] +
        [sum(s*w/5 for s,w in zip(scores,weights))
         for scores in providers.values()]
    )

print("=== COMPARATIF DES FOURNISSEURS ===")
print("Scores indicatifs - hypothèses de travail\n")

for provider, scores, total in results:
    print(f"{provider:<20} : {total:.1f}/100")

print("\nCible préférentielle : Cloud Temple")
print("Alternative : OVHcloud")
print("Décision conditionnée aux preuves et devis")
print(f"\n[OK] {output}")
