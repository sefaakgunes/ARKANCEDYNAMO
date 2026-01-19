
$logFile = "final_cleanup_log.txt"
"Script Basladi" | Out-File $logFile

try {
    $content = [System.IO.File]::ReadAllText("index.html", [System.Text.Encoding]::UTF8)
}
catch {
    "Dosya OKUNAMADI" | Out-File $logFile -Append
    exit
}

# Patterns to delete (titles or subtitles)
$deletePatterns = @(
    "Düğüm Endeksi",
    "Index of Nodes",
    "Renk Oluşturma",
    "Color.ByARGB",
    "Renk Aralığı",
    "Color Range",
    "Renk Özellikleri",
    "Actions",
    "Renk Bileşenleri",
    "Query",
    "Geometriye Renk Atama",
    "Sık Kullanılan Düğümler",
    "Veri İzleme",
    "Watch & Preview",
    "Watch Düğümü",
    "Watch Node"
)

# Split into header and slides
$parts = $content -split '<section class="slide"'
$header = $parts[0]
$slidesMatched = $parts[1..($parts.Count - 1)]

$newList = [System.Collections.ArrayList]::new()
foreach ($sRaw in $slidesMatched) {
    $s = '<section class="slide"' + $sRaw
    $shouldDelete = $false
    
    # Check title/content for delete patterns
    foreach ($p in $deletePatterns) {
        # Using a more robust match including HTML-encoded characters if necessary
        if ($s -like "*$p*") {
            $shouldDelete = $true
            "Deleting slide matching: $p" | Out-File $logFile -Append
            break
        }
    }
    
    if (-not $shouldDelete) {
        $null = $newList.Add($s)
    }
}

"New slide count: $($newList.Count)" | Out-File $logFile -Append

# Rebuild and re-index
$sb = [System.Text.StringBuilder]::new()
$null = $sb.Append($header)

for ($i = 0; $i -lt $newList.Count; $i++) {
    $newId = $i + 1
    $sContent = $newList[$i]
    $updated = $sContent -replace 'id="slide-\d+"', "id=""slide-$newId"""
    $null = $sb.Append($updated)
}

# Update total slide count in footer
$finalContent = $sb.ToString()
if ($finalContent -match '(?s)(<div class="slide-number".*?>).*?(</div>)') {
    # Find the current number part and replace the total
    # The format is usually "X / Y" or similar
    $finalContent = $finalContent -replace '(?s)(<div class="slide-number".*?>).*?(</div>)', "`$1 1 / $($newList.Count) `$2"
}

[System.IO.File]::WriteAllText("index.html", $finalContent, [System.Text.Encoding]::UTF8)
"Final Cleanup Bitti!" | Out-File $logFile -Append
