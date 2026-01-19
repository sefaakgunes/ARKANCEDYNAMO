
$content = [System.IO.File]::ReadAllText("index.html", [System.Text.Encoding]::UTF8)
$parts = $content -split '<section class="slide"'
$header = $parts[0]
$slides = $parts[1..($parts.Count - 1)]

$newList = [System.Collections.ArrayList]::new()
# Slide 59 is at index 58
for ($i = 0; $i -lt $slides.Count; $i++) {
    if ($i -eq 58) {
        continue
    }
    $null = $newList.Add('<section class="slide"' + $slides[$i])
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
