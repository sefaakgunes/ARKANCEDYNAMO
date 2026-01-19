
import re
import os

html_path = r"c:\Users\sefaa\.gemini\antigravity\scratch\dynamo_training_presentation\index.html"

# New Slide Content
new_slide_html = """
            <section class="slide" id="slide-64">
                <div class="content technical-slide">
                    <h2 class="section-title">Alıştırma 2: Çizgi Oluşturma (Creating Lines)</h2>
                    <div class="tech-grid" style="grid-template-columns: 1.4fr 1fr; gap: 2rem;">
                        <div class="tech-card" style="text-align: left; font-size: 0.9rem;">
                            <h3 style="color:var(--accent-color)">İki Nokta Arası Çizgi</h3>
                            <p>Noktalar, çizgiler gibi daha yüksek boyutlu geometrileri oluşturmak için temel yapıtaşıdır. <strong>Line.ByStartPointEndPoint</strong> düğümü en yaygın yöntemdir.</p>
                            
                            <div class="code-block" style="background:#2d2d2d; color:#cccccc; padding:0.8rem; border-radius:6px; font-family:monospace; border-left: 3px solid #00C1A9; margin-top: 1rem; font-size: 0.85rem;">
                                // 1. İki nokta oluşturun:<br>
                                p1 = Point.ByCoordinates(3, 10, 2);<br>
                                p2 = Point.ByCoordinates(-15, 7, 0.5);<br><br>
                                // 2. Çizgiyi oluşturun:<br>
                                l = Line.ByStartPointEndPoint(p1, p2);
                            </div>

                            <div style="margin-top: 1.5rem; background: rgba(0,0,0,0.05); padding: 1rem; border-radius: 8px;">
                                <h4 style="color:#FFC107; margin-bottom:0.5rem; font-size: 0.95rem;">Adım Adım Uygulama:</h4>
                                <ol style="margin-left: 1.2rem; line-height: 1.6; font-size: 0.85rem;">
                                    <li>Sağ tık arama menüsünden <strong>Point.ByCoordinates</strong> düğümünü iki kez ekleyin.</li>
                                    <li>Koordinat değerlerini (X, Y, Z) belirlemek için <strong>Number Slider</strong> veya <strong>Code Block</strong> kullanın.</li>
                                    <li>Kütüphaneden veya sağ tık ile <strong>Line.ByStartPointEndPoint</strong> düğümünü çağırın.</li>
                                    <li>Birinci noktayı <strong>startPoint</strong> girişine, ikinci noktayı <strong>endPoint</strong> girişine bağlayın.</li>
                                </ol>
                            </div>
                        </div>
                        <div class="tech-card" style="padding: 1rem; background: white; border-radius: 8px; display:flex; align-items:center; justify-content:center;">
                            <img src="assets/geo_basics_line.png" alt="Creating Line Exercise" style="width: 100%; border-radius: 4px; box-shadow: 0 4px 15px rgba(0,0,0,0.1);">
                        </div>
                    </div>
                </div>
            </section>
"""

with open(html_path, 'r', encoding='utf-8') as f:
    content = f.read()

# Append logic similar to previous script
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

print(f"Added Line Exercise slide. Total count: {new_total}")
