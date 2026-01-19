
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

# 2. Extract and Move Target Slide
target_title = "İlk Adım (Uygulama)"
target_slide = None
target_index = -1

# Find the slide
for i, slide in enumerate(slides_content):
    if target_title in slide:
        target_slide = slide
        target_index = i
        break

if target_slide:
    print(f"Moving '{target_title}' from index {target_index} to 17 (Slide 18)")
    # Remove from old position
    slides_content.pop(target_index)
    
    # Insert at new position (Index 17 becomes Slide 18 because list is 0-indexed)
    # The user wants it to BE the 18th slide.
    # List indices: 0..16 are the first 17 slides. So we insert at index 17.
    slides_content.insert(17, target_slide)
else:
    print(f"Error: Slide '{target_title}' not found.")
    exit()

# 3. Re-index IDs
reindexed_slides = []
for i, slide in enumerate(slides_content):
    new_id = f"slide-{i+1}"
    slide = re.sub(r'id=["\']slide-[\d]+["\']', f'id="{new_id}"', slide, 1)
    reindexed_slides.append(slide)

# 4. Save
final_html = header + "\n\n".join(reindexed_slides) + footer

with open(html_path, 'w', encoding='utf-8') as f:
    f.write(final_html)

print("Slide moved successfully.")
