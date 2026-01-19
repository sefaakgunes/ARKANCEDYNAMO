
$content = [System.IO.File]::ReadAllText("index.html", [System.Text.Encoding]::UTF8)
$parts = $content -split '<section class="slide"'
$header = $parts[0]
$slidesMatched = $parts[1..($parts.Count - 1)]

$newList = [System.Collections.ArrayList]::new()
foreach ($sRaw in $slidesMatched) {
    $s = '<section class="slide"' + $sRaw
    # Deleting "Sık Kullanılan Düğümler" specifically
    if ($s -match "Sık Kullanılan Düğümler" -or $s -match "Sk Kullanlan Dmler" -or $s -match "S.k Kullan.lan D..ümler") {
        continue
    }
    $null = $newList.Add($s)
}

$sb = [System.Text.StringBuilder]::new()
$null = $sb.Append($header)
for ($i = 0; $i -lt $newList.Count; $i++) {
    $newId = $i + 1
    $updated = $newList[$i] -replace 'id="slide-\d+"', "id=""slide-$newId"""
    $null = $sb.Append($updated)
}

$finalContent = $sb.ToString()
if ($finalContent -match '(?s)(<div class="slide-number".*?>).*?(</div>)') {
    $finalContent = $finalContent -replace '(?s)(<div class="slide-number".*?>).*?(</div>)', "`$1 1 / $($newList.Count) `$2"
}

[System.IO.File]::WriteAllText("index.html", $finalContent, [System.Text.Encoding]::UTF8)
