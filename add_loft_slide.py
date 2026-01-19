
import re
import os

html_path = r"c:\Users\sefaa\.gemini\antigravity\scratch\dynamo_training_presentation\index.html"

# New Slide Content for Loft
new_slide_html = """
            <section class="slide" id="slide-65">
                <div class="content technical-slide">
                    <h2 class="section-title">Alıştırma 3: Yüzey Oluşturma (Lofting)</h2>
                    <div class="tech-grid" style="grid-template-columns: 1.4fr 1fr; gap: 2rem;">
                        <div class="tech-card" style="text-align: left; font-size: 0.85rem;">
                            <h3 style="color:var(--accent-color)">Kesitlerden Yüzeye</h3>
                            <p>Çizgiler bir araya gelerek yüzeyleri (Surfaces) oluşturur. <strong>Surface.ByLoft</strong> komutu, bir dizi çizgiyi "ara kesitler" gibi kullanarak aralarını doldurur.</p>
                            
                            <div class="code-block" style="background:#2d2d2d; color:#cccccc; padding:0.8rem; border-radius:6px; font-family:monospace; border-left: 3px solid #00C1A9; margin-top: 1rem; font-size: 0.8rem; overflow-x: auto;">
                                // 1. Noktalar (Points):<br>
                                p1 = Point.ByCoordinates(3, 10, 2);<br>
                                p2 = Point.ByCoordinates(-15, 7, 0.5);<br>
                                p3 = Point.ByCoordinates(5, -3, 5);<br>
                                p4 = Point.ByCoordinates(-5, -6, 2);<br>
                                p5 = Point.ByCoordinates(9, -10, -2);<br>
                                p6 = Point.ByCoordinates(-11, -12, -4);<br><br>
                                // 2. Çizgiler (Lines):<br>
                                l1 = Line.ByStartPointEndPoint(p1, p2);<br>
                                l2 = Line.ByStartPointEndPoint(p3, p4);<br>
                                l3 = Line.ByStartPointEndPoint(p5, p6);<br><br>
                                // 3. Yüzey (Loft):<br>
                                surf = Surface.ByLoft({l1, l2, l3});
                            </div>

                            <div style="margin-top: 1rem; background: rgba(0,0,0,0.05); padding: 0.8rem; border-radius: 8px;">
                                <h4 style="color:#FFC107; margin-bottom:0.5rem; font-size: 0.9rem;">Püf Noktası: Liste Oluşturma (List Create)</h4>
                                <p style="line-height: 1.5; font-size: 0.85rem;">
                                    <strong>Surface.ByLoft</strong> düğümü giriş olarak tek bir kablo (Liman) bekler. 
                                    Ancak bizim elimizde 3 ayrı çizgi var (l1, l2, l3). <br>
                                    Bunları tek bir pakette göndermek için <strong>List.Create</strong> düğümünü veya 
                                    süslü parantez <strong>{ }</strong> yöntemini kullanmalısınız.
                                </p>
                            </div>
                        </div>
                        <div class="tech-card" style="padding: 1rem; background: white; border-radius: 8px; display:flex; align-items:center; justify-content:center;">
                            <img src="assets/geo_basics_loft.png" alt="Loft Surface Exercise" style="width: 100%; border-radius: 4px; box-shadow: 0 4px 15px rgba(0,0,0,0.1);">
                        </div>
                    </div>
                </div>
            </section>
"""

with open(html_path, 'r', encoding='utf-8') as f:
    content = f.read()

# Append logic
slide_pattern = re.compile(r'(<section[^>]*class=["\']slide[^>]*id=["\']slide-[\d]+["\'][^>]*>.*?</section>)', re.DOTALL)
all_slides = list(slide_pattern.finditer(content))

if not all_slides:
    print("Error: No slides found")
    exit()

last_slide_end = all_slides[-1].end()
top_part = content[:last_slide_end]
bottom_part = content[last_slide_end:]

final_html = top_part + "\n\n" + new_slide_html + bottom_part

# Update Footer Count
new_total = len(all_slides) + 1
final_html = re.sub(r'id="slideNumber">\d+\s*/\s*\d+', f'id="slideNumber">1 / {new_total}', final_html)

with open(html_path, 'w', encoding='utf-8') as f:
    f.write(final_html)

print(f"Added Loft Exercise slide. Total count: {new_total}")
