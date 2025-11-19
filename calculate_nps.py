import csv

# Read the CSV file
scores = []
with open('nps_and_descriptions_only.csv', 'r', encoding='utf-8') as f:
    reader = csv.reader(f)
    next(reader)  # Skip header
    for row in reader:
        if row and row[0].strip():  # Make sure there's a score
            try:
                score = int(row[0])
                scores.append(score)
            except ValueError:
                pass  # Skip non-numeric values

# Calculate NPS
total = len(scores)
promoters = sum(1 for s in scores if s >= 9)
passives = sum(1 for s in scores if 7 <= s <= 8)
detractors = sum(1 for s in scores if s <= 6)

promoter_pct = (promoters / total) * 100
detractor_pct = (detractors / total) * 100
nps = promoter_pct - detractor_pct

print(f"Total responses: {total}")
print(f"Promoters (9-10): {promoters} ({promoter_pct:.1f}%)")
print(f"Passives (7-8): {passives} ({passives/total*100:.1f}%)")
print(f"Detractors (0-6): {detractors} ({detractor_pct:.1f}%)")
print(f"\nNPS Score: {nps:.1f}")
