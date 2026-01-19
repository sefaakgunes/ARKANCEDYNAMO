
import re
import os

# Paths
base_dir = r"c:\Users\sefaa\.gemini\antigravity\scratch\dynamo_training_presentation"
html_path = os.path.join(base_dir, "index.html")

with open(html_path, 'r', encoding='utf-8') as f:
    content = f.read()

# 1. Extraction: Get all slides
slide_pattern = re.compile(r'(<section[^>]*class=["\']slide[^>]*>.*?</section>)', re.DOTALL)
slides_raw = slide_pattern.findall(content)

# Map Content to Title
def get_slide_info(html):
    # Try H1, then H2, then data-text
    title = ""
    # Check H1
    h1_match = re.search(r'<h1[^>]*>(.*?)</h1>', html, re.DOTALL)
    if h1_match:
        # Check if it has data-text (glitch effect)
        dt_match = re.search(r'data-text=["\'](.*?)["\']', h1_match.group(0))
        if dt_match:
            title = dt_match.group(1)
        else:
            title = re.sub(r'<[^>]+>', '', h1_match.group(1)).strip()
    
    # Check H2 if no H1 title found
    if not title:
        h2_match = re.search(r'<h2[^>]*>(.*?)</h2>', html, re.DOTALL)
        if h2_match:
            title = re.sub(r'<[^>]+>', '', h2_match.group(1)).strip()
            
    return {"title": title, "html": html}

slides = [get_slide_info(s) for s in slides_raw]

# 2. Define the Target Order
# Using partial title matching to be robust
target_order_titles = [
    # BLOCK 1: Vision & Motivation
    "DYNAMO EĞİTİMİ",
    "Eğitmen Hakkında",
    "Eğitim İçeriği",
    "BÖLÜM 1", # Dynamo'ya Giriş Header
    "Dynamo Nedir ve Nasıl Çalışır?",
    "Dynamo'nun Özellikleri",
    "Kullanım Alanları",
    "Neden Kullanmalıyız?",
    "Çalışma Süreci", # The Process
    "Başlatma", # Launch
    "BÖLÜM 2", # Dynamo Player Header
    "Dynamo Player Kullanma",
    "Player Arayüzü",
    "Mutfak vs Restoran",
    "Neler Yapılabilir?",
    "Is Input / Is Output",
    "Verimli Çalışma Akışı",

    # BLOCK 2: Interface & Anatomy
    "BÖLÜM 3", # Interface Header
    "Dynamo Arayüzünü Tanıma", # Header subtitle usually
    "Main Workspace",
    "Active Tabs",
    "Preview Mode",
    "Navigasyon", # Zoom/Pan Controls
    "Düğüm Seçimi", # Node in Workspace
    "Düğüm (Node) Anatomisi",
    "Detaylı Bilgi", # Tool Tip -> MOVED HERE
    "Watch 3D",
    "Yardım & Kaynaklar",

    # BLOCK 3: Basic Toolkit (Library & Wires) -> MOVED UP BEFORE SCENARIO
    "Kütüphane (Library)",
    "Temel Kategoriler",
    "Kategori Hiyerarşisi",
    "Hızlı Arama",
    "Hiyerarşik Arama",
    "Benzer İsimli Düğümler",
    "İsimlendirme İstisnaları",
    "Kablo Oluşturma",
    "Kablo Silme",
    "Çoklu Kablo Bağlantısı",
    "Kablo Çoğaltma",
    "Kablo Görünümü",
    "Kabloları Gizleme",
    "Münferit Kablo Gizleme",
    "Temel Düğümler ve Kavramlar",
    "Sık Kullanılan Düğümler",
    "Girdi Düğümleri",

    # BLOCK 4: Logic & Execution
    "Matematiksel Operatörler",
    "Çalıştırma Modları", # Execution

    # BLOCK 5: Application (Scenario 1)
    "Dans Eden Gökdelen (Part 1)",
    "Dans Eden Gökdelen (Part 2)",

    # BLOCK 6: Data & Advanced
    "Alıştırma: Liste İşlemleri",
    "Lacing", # Veri Eşleştirme
    "Code Block", # DesignScript -> MOVED HERE

    # BLOCK 7: Organization & Debugging
    "Düğüm Hizalama",
    "Gruplama ve İsimlendirme",
    "Renk Kodlama",
    "Hata ve Uyarılar",
    "Hataları Yönetme", # Debugging
    "Düğüm Dondurma",

    # BLOCK 8: Technical Settings (Moved to End)
    "Aktif Doküman Kontrolü",
    "Görüntü Olarak Dışa Aktar",
    "Arkaplan Önizlemeleri",
    "Render Hassasiyeti",
    "Geometri Ölçeklendirme", # Scaling
    "Paket Yönetimi",
    "Yüklü Paketler",
    "Paket Dosya Konumları",

    # FINAL
    "İlk Adım", # App
    "TEŞEKKÜRLER"
]

# 3. Reordering Logic
ordered_slides = []
used_indices = set()

for target in target_order_titles:
    found_idx = None
    # Find matching slide not already used
    for i, s in enumerate(slides):
        if i in used_indices:
            continue
        if target.lower() in s['title'].lower():
            found_idx = i
            break
            
    if found_idx is not None:
        ordered_slides.append(slides[found_idx])
        used_indices.add(found_idx)
    else:
        print(f"Warning: Could not find slide for target '{target}'")

# Add leftovers
for i, s in enumerate(slides):
    if i not in used_indices:
        print(f"Adding leftover slide: {s['title']}")
        ordered_slides.append(s)

# 4. Process Content (Re-index IDs)
final_slides_html = []
for i, s in enumerate(ordered_slides):
    html = s['html']
    # Replace ID
    new_id = f"slide-{i+1}"
    html = re.sub(r'id=["\']slide-[\w-]+["\']', f'id="{new_id}"', html, 1)
    final_slides_html.append(html)

# 5. Fix Curriculum Links (Slide 3)
# We need to map chapter headers to their new IDs
# 1. Dynamo'ya Giriş -> BÖLÜM 1
# 2. Dynamo Player -> BÖLÜM 2
# 3. Arayüz Tanıma -> BÖLÜM 3
# 4. Revit & Veri -> Not strictly linked in this reorder, but let's check.

def get_slide_number(title_snippet):
    for i, s in enumerate(ordered_slides):
        if title_snippet.lower() in s['title'].lower():
            return i + 1
    return 1

nav_intro = get_slide_number("BÖLÜM 1")
nav_player = get_slide_number("BÖLÜM 2")
nav_ui = get_slide_number("BÖLÜM 3")

# Locate Curriculum slide in the new list
curr_idx = -1
for i, s in enumerate(ordered_slides):
    if "Eğitim İçeriği" in s['title']:
        curr_idx = i
        break

if curr_idx != -1:
    h = final_slides_html[curr_idx]
    # Regex replacement for onclicks
    # Note: The HTML structure is fairly specific: onclick="goToSlide(X)"
    # We'll replace the text based on context
    
    # 1. Intro
    h = re.sub(r'(onclick="goToSlide\()\d+(\)"[^>]*><span>1\.</span>)', fr'\g<1>{nav_intro}\g<2>', h)
    # 2. Player
    h = re.sub(r'(onclick="goToSlide\()\d+(\)"[^>]*><span>2\.</span>)', fr'\g<1>{nav_player}\g<2>', h)
    # 3. UI
    h = re.sub(r'(onclick="goToSlide\()\d+(\)"[^>]*><span>3\.</span>)', fr'\g<1>{nav_ui}\g<2>', h)
    
    final_slides_html[curr_idx] = h

# 6. Reassemble HTML
# Find Start of first slide and End of last slide (Original)
# To be safe, we look for the container <div class="slides">
start_marker = '<div class="slides">'
end_marker = '<div class="controls">' 
# Note: end_marker might vary if previous scripts messed it up, but "restore_ui.py" put it back.
# A safer way relies on Regex finding the block of slides.

# Find the start index of the first <section class="slide...
first_slide_start = content.find(slides_raw[0])

# Find the end index of the last slide
# using the exact string of the last found slide
last_slide_match = slides_raw[-1]
last_slide_end = content.find(last_slide_match) + len(last_slide_match)

# Construct new content
new_content = content[:first_slide_start] + "\n\n".join(final_slides_html) + content[last_slide_end:]

# Update slide counter in footer: 1 / N
total_slides = len(final_slides_html)
new_content = re.sub(r'id="slideNumber">\d+\s*/\s*\d+', f'id="slideNumber">1 / {total_slides}', new_content)

# Write Result
with open(html_path, 'w', encoding='utf-8') as f:
    f.write(new_content)

print(f"Pedagogical reorder complete. Total slides: {total_slides}")
