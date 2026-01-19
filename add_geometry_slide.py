
import re
import os

html_path = r"c:\Users\sefaa\.gemini\antigravity\scratch\dynamo_training_presentation\index.html"

# New Slide Content
new_slide_html = """
            <section class="slide" id="slide-63">
                <div class="content technical-slide">
                    <h2 class="section-title">Alıştırma 1: Geometri Temelleri (Geometry Basics)</h2>
                    <div class="tech-grid" style="grid-template-columns: 1.2fr 1fr; gap: 2rem;">
                        <div class="tech-card" style="text-align: left; font-size: 0.9rem;">
                            <h3 style="color:var(--accent-color)">Nokta Oluşturma (Constructors)</h3>
                            <p>En temel geometrik obje <strong>Nokta (Point)</strong>'dır. Geometri oluşturucuları genellikle <strong>"By"</strong> ön eki ile başlar.</p>
                            
                            <div style="margin-top: 1.5rem;">
                                <h4 style="color:#00C1A9; margin-bottom:0.5rem; font-size: 0.95rem;">1. Cartesian Coordinates</h4>
                                <p style="margin-bottom:0.5rem;">X, Y ve Z koordinatlarını girerek uzayda bir nokta oluşturur.</p>
                                <div class="code-block" style="background:#2d2d2d; color:#cccccc; padding:0.8rem; border-radius:6px; font-family:monospace; border-left: 3px solid #00C1A9;">
                                    x = 10;<br>
                                    y = 2.5;<br>
                                    z = -6;<br>
                                    p = Point.ByCoordinates(x, y, z);
                                </div>
                            </div>

                            <div style="margin-top: 1.5rem;">
                                <h4 style="color:#FFC107; margin-bottom:0.5rem; font-size: 0.95rem;">2. Spherical Coordinates</h4>
                                <p style="margin-bottom:0.5rem;">Bir küre yüzeyi üzerinde nokta oluşturur.</p>
                                <div class="code-block" style="background:#2d2d2d; color:#cccccc; padding:0.8rem; border-radius:6px; font-family:monospace; border-left: 3px solid #FFC107;">
                                    radius = 5;<br>
                                    theta = 75.5;<br>
                                    phi = 120.3;<br>
                                    p = Point.BySphericalCoordinates(cs, radius, theta, phi);
                                </div>
                            </div>
                        </div>
                        <div class="tech-card" style="padding: 1rem; background: white; border-radius: 8px; display:flex; align-items:center; justify-content:center;">
                            <img src="assets/geo_basics_point.png" alt="Geometry Basics Point" style="width: 100%; border-radius: 4px; box-shadow: 0 4px 15px rgba(0,0,0,0.1);">
                        </div>
                    </div>
                </div>
            </section>
"""

with open(html_path, 'r', encoding='utf-8') as f:
    content = f.read()

# Find the end of the last slide section to insert before it closes or before the footer widgets
# Looking for the last </section> and appending after it.
# Actually, we want to append AFTER the currently last slide.
slide_pattern = re.compile(r'(<section[^>]*class=["\']slide[^>]*id=["\']slide-[\d]+["\'][^>]*>.*?</section>)', re.DOTALL)
all_slides = list(slide_pattern.finditer(content))

if not all_slides:
    print("Error: No slides found")
    exit()

last_slide_end = all_slides[-1].end()

# Split content
top_part = content[:last_slide_end]
bottom_part = content[last_slide_end:]

# Insert new slide
final_html = top_part + "\n\n" + new_slide_html + bottom_part

# Update Slide IDs just in case, but mainly update the Footer Count
# First, let's count total slides now
new_total = len(all_slides) + 1

# Re-index all slides to be safe (ensure 1 to 63)
# We can do a quick pass or just trust the append if the previous IDs were 1..62.
# Let's re-run the id fixer part ensuring the new slide gets the correct ID if my hardcoded ID is wrong
final_slides_pattern = re.compile(r'(<section[^>]*class=["\']slide[^>]*id=["\']slide-[\d]+["\'][^>]*>.*?</section>)', re.DOTALL)
final_slides_iter = list(final_slides_pattern.finditer(final_html))

reconstructed_slides = []
for i, m in enumerate(final_slides_iter):
    slide_content = m.group(0)
    # Ensure ID is slide-{i+1}
    slide_content = re.sub(r'id=["\']slide-[\d]+["\']', f'id="slide-{i+1}"', slide_content, 1)
    reconstructed_slides.append(slide_content)

# Reassemble everything
header_end = all_slides[0].start() # Actually this logic is brittle if there are other things.
# Better strategy: keep header from original, footer from original, replace ALL slides loop.
first_slide_start = all_slides[0].start()
last_slide_end_original = all_slides[-1].end()

header = content[:first_slide_start]
footer = content[last_slide_end_original:] 
# wait, bottom_part was previously defined as content[last_slide_end:] which IS the footer basically.

new_content_body = "\n\n".join(reconstructed_slides)

# Fix footer count
footer = re.sub(r'id="slideNumber">\d+\s*/\s*\d+', f'id="slideNumber">1 / {new_total}', bottom_part)

result_html = header + new_content_body + footer

with open(html_path, 'w', encoding='utf-8') as f:
    f.write(result_html)

print(f"Added new slide. Total count: {new_total}")
