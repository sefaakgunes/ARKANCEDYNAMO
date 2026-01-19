
import os

html_path = r"c:\Users\sefaa\.gemini\antigravity\scratch\dynamo_training_presentation\index.html"

with open(html_path, 'r', encoding='utf-8') as f:
    lines = f.readlines()

# Find the end of the last slide
last_idx = -1
for i, line in enumerate(lines):
    if '</section>' in line:
        last_idx = i

if last_idx != -1:
    new_lines = lines[:last_idx+1]
    suffix = """
        </div>

        <div class="controls">
            <button class="control-btn prev" id="prevBtn">←</button>
            <div class="slide-number" id="slideNumber">1 / 65</div>
            <button class="control-btn next" id="nextBtn">→</button>
            <div class="progress-bar">
                <div class="progress" id="progress"></div>
            </div>
        </div>

        <div class="ui-elements">
            <button class="back-to-menu" id="menuBtn">☰ İÇERİĞE DÖN</button>
            <button class="admin-btn" id="openAdminBtn" title="Slayt Yöneticisi">⚙️</button>
        </div>
    </div>

    <div class="bg-decoration">
        <div class="circle circle-1"></div>
        <div class="circle circle-2"></div>
    </div>

    <!-- Admin Panel / Slide Manager Modal -->
    <div class="admin-overlay" id="adminOverlay">
        <div class="admin-modal">
            <div class="admin-header">
                <h2>Slayt Yöneticisi</h2>
                <button class="close-admin" id="closeAdminBtn">&times;</button>
            </div>
            <p class="admin-hint">Slaytların yerini değiştirmek için sürükleyip bırakın. Sıralama bittiğinde
                "Sıralamayı
                Uygula" butonuna basın.</p>
            <div class="slide-list" id="slideList">
                <!-- Data will be populated by JS -->
            </div>
            <div class="admin-actions">
                <button class="action-btn apply" id="applyOrderBtn">Sıralamayı Uygula</button>
                <button class="action-btn copy" id="copyCodeBtn">Yeni Kodu Kopyala</button>
            </div>
        </div>
    </div>

    <script src="script.js"></script>
</body>

</html>
"""
    with open(html_path, 'w', encoding='utf-8') as f:
        f.writelines(new_lines)
        f.write(suffix)
    print("UI and Controls restored successfully.")
else:
    print("Could not find the end of the last slide.")
