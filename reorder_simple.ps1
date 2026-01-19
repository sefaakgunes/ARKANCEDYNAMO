
try {
    $content = Get-Content -Path "index.html" -Raw -Encoding UTF8
}
catch {
    Write-Host "Dosya okunamadı: $_"
    exit
}

# Split by slide start tag
# Note: This removes the tag, we need to add it back
$parts = $content -split '<section class="slide"'

if ($parts.Count -lt 2) {
    Write-Host "Slaytlar bulunamadı. Split başarısız."
    exit
}

# First part is header (before first slide)
$header = $parts[0]
$slides = $parts[1..($parts.Count - 1)]

# Process slides to objects
$slideObjects = @()
for ($i = 0; $i -lt $slides.Count; $i++) {
    $raw = $slides[$i]
    # Reconstruct full tag
    $fullSlide = '<section class="slide"' + $raw
    
    # Extract ID
    if ($fullSlide -match 'id="slide-(\d+)"') {
        $id = [int]$matches[1]
    }
    else {
        $id = -1
    }
    
    $slideObjects += @{
        id      = $id
        content = $fullSlide
    }
}

Write-Host "Bulunan Slayt: $($slideObjects.Count)"

# --- LOGIC ---
$finalList = [System.Collections.ArrayList]::new()
$deleteIds = @(59, 67, 68, 69, 70, 71, 72, 73, 74, 75)
$helpIds = @(76, 77, 78, 79)
$interfaceIds = @(60, 61, 62, 63, 64, 65)
$techIds = @(48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58)

# Ana Listeyi Oluştur (Silinecekler ve Taşınacaklar Hariç)
$masterList = @()
foreach ($s in $slideObjects) {
    if ($deleteIds -contains $s.id) { continue }
    if ($helpIds -contains $s.id) { continue }
    if ($interfaceIds -contains $s.id) { continue }
    if ($techIds -contains $s.id) { continue }
    
    $masterList += $s
}

$finalList.AddRange($masterList)

# --- INSERTION ---
# 1. UI (Help + Interface)
# Arayüz Tanıma'yı bul (Content içinde ara)
$uiIndex = -1
for ($i = 0; $i -lt $finalList.Count; $i++) {
    if ($finalList[$i].content -match "Arayüz Tanıma" -or $finalList[$i].content -match "User Interface") {
        $uiIndex = $i
        break
    }
}
if ($uiIndex -eq -1) { $uiIndex = 18 } # Fallback (Slide 19)

$insertPos = $uiIndex + 1

# Ekle: Help
foreach ($id in $helpIds) {
    foreach ($s in $slideObjects) { if ($s.id -eq $id) { $finalList.Insert($insertPos, $s); $insertPos++; break } }
}
# Ekle: Interface
foreach ($id in $interfaceIds) {
    foreach ($s in $slideObjects) { if ($s.id -eq $id) { $finalList.Insert($insertPos, $s); $insertPos++; break } }
}

# 2. Tech Insertion (Exercise Öncesi)
$exIndex = -1
for ($i = 0; $i -lt $finalList.Count; $i++) {
    if ($finalList[$i].content -match "Alıştırma" -or $finalList[$i].content -match "Workshop") {
        $exIndex = $i
        break
    }
}
# Fallback: slide-43 (orijinal ID'ye göre değil, çünkü ID'ler karışık olabilir, içerik daha güvenli)
if ($exIndex -eq -1) { 
    # Find original slide-43 in masterList? No, in finalList.
    # It might have shifted. But slide-43 was NOT moved, so it should be in finalList.
    for ($i = 0; $i -lt $finalList.Count; $i++) {
        if ($finalList[$i].id -eq 43) { $exIndex = $i; break }
    }
}

Write-Host "Inserting Tech at index: $exIndex"

if ($exIndex -ne -1) {
    foreach ($id in $techIds) {
        foreach ($s in $slideObjects) { if ($s.id -eq $id) { $finalList.Insert($exIndex, $s); $exIndex++; break } }
    }
}

# --- REBUILD ---
$newContent = $header
for ($i = 0; $i -lt $finalList.Count; $i++) {
    $newId = $i + 1
    $s = $finalList[$i]
    $updated = $s.content -replace 'id="slide-\d+"', "id=""slide-$newId"""
    $newContent += $updated
}

# Footer Update with regex - dealing with potential newlines
# Just replace the specific ID container content if possible
if ($newContent -match '(<div class="slide-number".*?>).*?(</div>)') {
    $newContent = $newContent -replace '(<div class="slide-number".*?>).*?(</div>)', "`$1 1 / $($finalList.Count) `$2"
}

$newContent | Set-Content "index_v2.html" -Encoding UTF8
Write-Host "Tamamlandı. Yeni dosya: index_v2.html"
