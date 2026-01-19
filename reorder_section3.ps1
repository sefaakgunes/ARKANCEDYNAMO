
$logFile = "reorder_section3_log.txt"
"Script Basladi" | Out-File $logFile

$content = [System.IO.File]::ReadAllText("index.html", [System.Text.Encoding]::UTF8)
$parts = $content -split '<section class="slide"'
$header = $parts[0]
$slides = $parts[1..($parts.Count - 1)]

$slideObjects = [System.Collections.ArrayList]::new()
for ($i = 0; $i -lt $slides.Count; $i++) {
    $fullSlide = '<section class="slide"' + $slides[$i]
    $title = ""
    # Extract title from h1 or h2
    if ($fullSlide -match '<h[12][^>]*?>(.*?)</h[12]>') {
        $title = $matches[1]
    }
    $null = $slideObjects.Add(@{ title = $title; content = $fullSlide; handled = $false })
}

# Find Section 3 start (Slide 16)
$section3StartIdx = -1
for ($i = 0; $i -lt $slideObjects.Count; $i++) {
    if ($slideObjects[$i].content -match 'id="slide-16"') {
        $section3StartIdx = $i
        break
    }
}

"Section 3 start index: $section3StartIdx" | Out-File $logFile -Append

if ($section3StartIdx -eq -1) { exit }

# 1. Navigasyon Grubu
$navigationPatterns = @(
    "BÖLÜM 3",
    "Arayüzünü Tanıma",
    "Main Workspace",
    "Active Tabs",
    "Preview Mode",
    "Navigasyon",
    "Düğüm Seçimi"
)

# 2. Düğüm & Kablo Mantığı
$nodeWirePatterns = @(
    "Anatomisi",
    "Creating Wires",
    "Removing Wires",
    "Multiple Wires",
    "Duplicate Wires",
    "Highlighting",
    "Hide Wires",
    "Individual Hiding",
    "Watch & Watch 3D"
)

# 3. Temel İşlemler
$basicOpsPatterns = @(
    "Matematiksel Operatörler",
    "Operatörlerle Hesaplama"
)

# 4. Uygulama: Gökdelen
$skyscrapersPatterns = @(
    "Gökdelen \(Part 1\)",
    "Gökdelen \(Part 2\)"
)

# 5. Düzen
$organizationPatterns = @(
    "Groups",
    "Align Selection",
    "Renk Kodlaması"
)

# 6. Listeler & Lacing & Execution
$listPatterns = @(
    "Lacing",
    "Listeler",
    "Liste İşlemleri",
    "Execution",
    "Freezing Nodes",
    "Warnings",
    "Debugging"
)

# 7. Teknik Ayarlar
$technicalPatterns = @(
    "Tool Tip",
    "Active Document",
    "Export as Image",
    "Background Previews",
    "Package Manager",
    "Installed Packages",
    "Package Settings",
    "Scaling",
    "Render Precision"
)

$allPatterns = $navigationPatterns + $nodeWirePatterns + $basicOpsPatterns + $skyscrapersPatterns + $organizationPatterns + $listPatterns + $technicalPatterns

$newSortedSlides = [System.Collections.ArrayList]::new()

# Step 0: Add prefix slides (Slide 1-15)
for ($i = 0; $i -lt $section3StartIdx; $i++) {
    $null = $newSortedSlides.Add($slideObjects[$i])
    $slideObjects[$i].handled = $true
}

# Step 1: Add patterned slides in order
foreach ($p in $allPatterns) {
    for ($i = 0; $i -lt $slideObjects.Count; $i++) {
        if ($slideObjects[$i].handled) { continue }
        if ($slideObjects[$i].title -match $p -or $slideObjects[$i].content -match $p) {
            $null = $newSortedSlides.Add($slideObjects[$i])
            $slideObjects[$i].handled = $true
            "Added slide ($p): $($slideObjects[$i].title)" | Out-File $logFile -Append
            break
        }
    }
}

# Step 2: Add remaining slides (Section 4 and beyond)
for ($i = 0; $i -lt $slideObjects.Count; $i++) {
    if (-not $slideObjects[$i].handled) {
        $null = $newSortedSlides.Add($slideObjects[$i])
        $slideObjects[$i].handled = $true
        "Added remaining: $($slideObjects[$i].title)" | Out-File $logFile -Append
    }
}

# Re-build and re-index
$sb = [System.Text.StringBuilder]::new()
$null = $sb.Append($header)
for ($i = 0; $i -lt $newSortedSlides.Count; $i++) {
    $newId = $i + 1
    $s = $newSortedSlides[$i]
    $updated = $s.content -replace 'id="slide-\d+"', "id=""slide-$newId"""
    $null = $sb.Append($updated)
}

[System.IO.File]::WriteAllText("index.html", $sb.ToString(), [System.Text.Encoding]::UTF8)
"Final count: $($newSortedSlides.Count)" | Out-File $logFile -Append
