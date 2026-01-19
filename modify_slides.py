
import re
import os

html_path = r"c:\Users\sefaa\.gemini\antigravity\scratch\dynamo_training_presentation\index.html"

with open(html_path, 'r', encoding='utf-8') as f:
    content = f.read()

# 1. Split into slides
# We look for <section class="slide" id="slide-...">
slide_pattern = re.compile(r'(<section[^>]*class=["\']slide[^>]*id=["\']slide-[\d]+["\'][^>]*>.*?</section>)', re.DOTALL)

# We need to preserve the header and footer parts
# Find first slide start
first_slide_match = slide_pattern.search(content)
if not first_slide_match:
    print("Error: No slides found")
    exit()

start_index = first_slide_match.start()
# Find end of last slide
all_slides = list(slide_pattern.finditer(content))
end_index = all_slides[-1].end()

header = content[:start_index]
footer = content[end_index:]

slides_content = [m.group(0) for m in all_slides]

# 2. Filter and Modify
new_slides = []
removed_count = 0

for slide in slides_content:
    # Check for deletion target
    if "Temel Kategoriler (Core)" in slide:
        print("Removing slide: Temel Kategoriler (Core)")
        removed_count += 1
        continue
        
    # Check for Modification target (Düğüm Keşfi image)
    if "Kategori Hiyerarşisi (Hierarchy)" in slide and "Düğüm Keşfi" in slide:
        print("Resizing image in: Kategori Hiyerarşisi (Hierarchy)")
        # Regex to find the specific image and change width: 100% to width: 80%; margin: 0 auto;
        # Looking for img src="assets/uploaded_image_1768312508243.png"
        slide = slide.replace('style="width: 100%; display: block;"', 'style="width: 65%; display: block; margin: 0 auto;"')
        
    new_slides.append(slide)

# 3. Re-index IDs
reindexed_slides = []
for i, slide in enumerate(new_slides):
    new_id = f"slide-{i+1}"
    # Replace the id="..." part
    slide = re.sub(r'id=["\']slide-[\d]+["\']', f'id="{new_id}"', slide, 1)
    reindexed_slides.append(slide)

# 4. Update Footer Slide Count
new_total = len(reindexed_slides)
# Look for <div class="slide-number" id="slideNumber">X / Y</div> in footer
# But footer variable contains the text from `end_index` onwards.
# Actually, the footer might contain the control div.
# Let's just regex replace in the footer string.
footer = re.sub(r'id="slideNumber">\d+\s*/\s*\d+', f'id="slideNumber">1 / {new_total}', footer)

# 5. Reassemble
final_html = header + "\n\n".join(reindexed_slides) + footer

with open(html_path, 'w', encoding='utf-8') as f:
    f.write(final_html)

print(f"Process complete. Removed {removed_count} slides. Total slides: {new_total}")
