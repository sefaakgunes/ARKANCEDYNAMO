
import re
import os

html_path = r"c:\Users\sefaa\.gemini\antigravity\scratch\dynamo_training_presentation\index.html"

with open(html_path, 'r', encoding='utf-8') as f:
    content = f.read()

# 1. Split into slides
slide_pattern = re.compile(r'(<section[^>]*class=["\']slide[^>]*id=["\']slide-[\d]+["\'][^>]*>.*?</section>)', re.DOTALL)

first_slide_match = slide_pattern.search(content)
if not first_slide_match:
    print("Error: No slides found")
    exit()

start_index = first_slide_match.start()
all_slides = list(slide_pattern.finditer(content))
end_index = all_slides[-1].end()

header = content[:start_index]
footer = content[end_index:]
slides_content = [m.group(0) for m in all_slides]

# 2. Filter
new_slides = []
removed_count = 0
target_title = "Girdi Düğümleri (Input Nodes)"

for slide in slides_content:
    if target_title in slide:
        print(f"Removing slide with title: {target_title}")
        removed_count += 1
        continue
    new_slides.append(slide)

# 3. Re-index IDs
reindexed_slides = []
for i, slide in enumerate(new_slides):
    new_id = f"slide-{i+1}"
    slide = re.sub(r'id=["\']slide-[\d]+["\']', f'id="{new_id}"', slide, 1)
    reindexed_slides.append(slide)

# 4. Update Footer Slide Count
new_total = len(reindexed_slides)
footer = re.sub(r'id="slideNumber">\d+\s*/\s*\d+', f'id="slideNumber">1 / {new_total}', footer)

# 5. Save
final_html = header + "\n\n".join(reindexed_slides) + footer

with open(html_path, 'w', encoding='utf-8') as f:
    f.write(final_html)

print(f"Process complete. Removed {removed_count} slides. Total slides: {new_total}")
