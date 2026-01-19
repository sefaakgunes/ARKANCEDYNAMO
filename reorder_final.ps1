
$logFile = "reorder_log.txt"
"Script Basladi" | Out-File $logFile

try {
    # .NET kutuphanesi ile oku (Daha guvenilir)
    $content = [System.IO.File]::ReadAllText("index.html", [System.Text.Encoding]::UTF8)
    "Dosya okundu. Uzunluk: $($content.Length)" | Out-File $logFile -Append
}
catch {
    "Dosya OKUNAMADI: $_" | Out-File $logFile -Append
    exit
}

# Split
$parts = $content -split '<section class="slide"'
"Split parca sayisi: $($parts.Count)" | Out-File $logFile -Append

if ($parts.Count -lt 2) {
    "Slaytlar bulunamadi!" | Out-File $logFile -Append
    exit
}

$header = $parts[0]
$slides = $parts[1..($parts.Count - 1)]

$slideObjects = [System.Collections.ArrayList]::new()
for ($i = 0; $i -lt $slides.Count; $i++) {
    $raw = $slides[$i]
    $fullSlide = '<section class="slide"' + $raw
    
    $id = -1
    if ($fullSlide -match 'id="slide-(\d+)"') {
        $id = [int]$matches[1]
    }
    
    $null = $slideObjects.Add(@{ id = $id; content = $fullSlide })
}

"Toplam Slayt Objesi: $($slideObjects.Count)" | Out-File $logFile -Append

# --- LOGIC ---
$finalList = [System.Collections.ArrayList]::new()
$deleteIds = @(59, 67, 68, 69, 70, 71, 72, 73, 74, 75)
$helpIds = @(76, 77, 78, 79)
$interfaceIds = @(60, 61, 62, 63, 64, 65)
$techIds = @(48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58)

# Ana Liste (Filtrelenmis)
$masterList = [System.Collections.ArrayList]::new()
foreach ($s in $slideObjects) {
    if ($deleteIds -contains $s.id) { continue }
    if ($helpIds -contains $s.id) { continue }
    if ($interfaceIds -contains $s.id) { continue }
    if ($techIds -contains $s.id) { continue }
    
    $null = $masterList.Add($s)
}

$finalList.AddRange($masterList)
"Filtrelenmis Master List: $($finalList.Count)" | Out-File $logFile -Append

# --- INSERTION ---
# 1. UI Insertion
$uiIndex = 18 # Default slide-19 (0-indexed 18)
for ($i = 0; $i -lt $finalList.Count; $i++) {
    if ($finalList[$i].content -match "Arayüz Tanıma" -or $finalList[$i].content -match "User Interface") {
        $uiIndex = $i
        break
    }
}
"UI Index bulundu: $uiIndex" | Out-File $logFile -Append

$insertPos = $uiIndex + 1

# Grup Help Ekle -> Arayüz'den HEMEN SONRA
foreach ($id in $helpIds) {
    foreach ($s in $slideObjects) { if ($s.id -eq $id) { $finalList.Insert($insertPos, $s); $insertPos++; break } }
}

# Grup Interface Ekle -> Help'ten Sonra
foreach ($id in $interfaceIds) {
    foreach ($s in $slideObjects) { if ($s.id -eq $id) { $finalList.Insert($insertPos, $s); $insertPos++; break } }
}

# 2. Tech Insertion
$exIndex = -1
for ($i = 0; $i -lt $finalList.Count; $i++) {
    if ($finalList[$i].content -match "Alıştırma" -or $finalList[$i].content -match "Workshop") {
        $exIndex = $i
        break
    }
}
# Fallback slide-43
if ($exIndex -eq -1) {
    for ($i = 0; $i -lt $finalList.Count; $i++) {
        if ($finalList[$i].id -eq 43) { $exIndex = $i; break }
    }
}

"Tech Index bulundu: $exIndex" | Out-File $logFile -Append

if ($exIndex -ne -1) {
    foreach ($id in $techIds) {
        foreach ($s in $slideObjects) { if ($s.id -eq $id) { $finalList.Insert($exIndex, $s); $exIndex++; break } }
    }
}

"Final Liste Eleman: $($finalList.Count)" | Out-File $logFile -Append

# --- REBUILD ---
$sb = [System.Text.StringBuilder]::new()
$null = $sb.Append($header)

for ($i = 0; $i -lt $finalList.Count; $i++) {
    $newId = $i + 1
    $s = $finalList[$i]
    # Update ID
    $updated = $s.content -replace 'id="slide-\d+"', "id=""slide-$newId"""
    $null = $sb.Append($updated)
}

# Footer Update
$newContent = $sb.ToString()
if ($newContent -match '(<div class="slide-number".*?>).*?(</div>)') {
    $newContent = $newContent -replace '(<div class="slide-number".*?>).*?(</div>)', "`$1 1 / $($finalList.Count) `$2"
}

# SAVE
try {
    # .NET kutuphanesi ile yaz (UTF8)
    [System.IO.File]::WriteAllText("index.html", $newContent, [System.Text.Encoding]::UTF8)
    "Dosya yazildi! Basarili." | Out-File $logFile -Append
}
catch {
    "Yazma HATASI: $_" | Out-File $logFile -Append
}
