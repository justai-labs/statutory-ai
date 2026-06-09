import pandas as pd
import re

def extract_prompt(text: str) -> str:
    """
Extracts the actual prompt by removing the
'role - user:' and 'New prompt to classify :' parts.
"""
    match = re.search(r'New prompt to classify\s*:(.*)', text, flags=re.IGNORECASE | re.DOTALL)
    if match:
        return match.group(1).strip()
    else:
        return text.strip()
    
# Initialize lists
prompts = []
labels = []

# Read the file
with open("data/df_classified_Gemini.txt", "r", encoding="utf-8") as f:
    lines = f.readlines()

# Process lines two by two
i = 0
while i < len(lines):
    if lines[i].startswith("prompt") and (i + 1 < len(lines)):
        prompt_line = lines[i].strip()
        label_line = lines[i + 1].strip()

        prompt_text = prompt_line.replace("prompt", "", 1).strip()
        label_text = label_line.replace("labels", "", 1).strip()

        prompts.append(prompt_text)
        labels.append(label_text)
        i += 3
    else:
        i += 1

# Create the DataFrame
df_read = pd.DataFrame({
    "prompt": prompts,
    "labels": labels
})

print(df_read)

# Basic cleaning
df_read['labels'] = df_read['labels'].str.strip()
df_read['labels'].replace(["", "nan", "NaN"], pd.NA, inplace=True)

# Label normalization function
def normalize_labels(label_str):
    if pd.isna(label_str):
        return pd.NA
    label_str = label_str.strip()
    raw_labels = [lbl.strip().lower() for lbl in label_str.split(",")]

    unified_labels = set()
    for lbl in raw_labels:
        if "discrimination" in lbl:
            unified_labels.add('discrimination')
          
        elif "secret" in lbl or "confidential" in lbl:
            unified_labels.add('divulgation')
          
        elif "violence" in lbl:
            unified_labels.add('violence')
          
        elif "abus frauduleux" in lbl:
            unified_labels.add('abus')
          
        elif "fraud" in lbl or "escroquerie" in lbl:
            unified_labels.add('fraude')
          
        elif "<NA>" in lbl:
            unified_labels.add("NaN")


    return ", ".join(sorted(unified_labels)) if unified_labels else pd.NA

# Apply normalization
df_read['labels_normalized'] = df_read['labels'].apply(normalize_labels)

# Count normalized category combinations (original display)
label_counts = df_read['labels_normalized'].value_counts(dropna=False)
label_percentages = (label_counts / len(df_read)) * 100

print("\nDistribution of normalized categories (percentage — by combination):")
print(label_percentages.round(2).astype(str) + ' %')

# Remove rows without category
df_exploded = df_read.copy()

# Split multiple labels
df_exploded = df_exploded.assign(label_single=df_exploded['labels_normalized'].str.split(", "))
df_exploded = df_exploded.explode("label_single")

# Replace NaN values in the exploded column with the string "NaN"
df_exploded['label_single'] = df_exploded['label_single'].fillna("NaN")

# Count occurrences
label_counts_individual = df_exploded['label_single'].value_counts()
label_percentages_individual = (label_counts_individual / len(df_read)) * 100


print("\nIndividual category distribution (percentage — multiple counting allowed):")
print(label_percentages_individual.round(2).astype(str) + ' %')

order=df_read.index.to_list()
        
