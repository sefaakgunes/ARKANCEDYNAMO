
$logFile = "reindex_strict_log.txt"
"Starting Strict Re-index" | Out-File $logFile

$content = [System.IO.File]::ReadAllText("index.html", [System.Text.Encoding]::UTF8)

# Split by section tag
# Note: This regex split might consume the tag, so we rebuild it.
$parts = $content -split '(<section class="slide".*?>)'

# $parts[0] is header (before first section)
# $parts[1] is first section tag
# $parts[2] is first section content
# $parts[3] is second section tag
# ...

$sb = [System.Text.StringBuilder]::new()
$null = $sb.Append($parts[0])

$slideCount = 0

for ($i = 1; $i -lt $parts.Count; $i += 2) {
    if ($i + 1 -ge $parts.Count) { break }
    
    $tag = $parts[$i]
    $slideContent = $parts[$i + 1]
    
    $slideCount++
    
    # Replace ID in the tag
    # Regex to replace id="slide-..." or add it if missing (though we assume it exists based on previous structure)
    if ($tag -match 'id="slide-\d+"') {
        $newTag = $tag -replace 'id="slide-\d+"', "id=""slide-$slideCount"""
    }
    else {
        # If no ID, append it (simple approach, assumes standard tag structure)
        $newTag = $tag -replace '>', " id=""slide-$slideCount"">"
    }
    
    $null = $sb.Append($newTag)
    $null = $sb.Append($slideContent)
}

$finalContent = $sb.ToString()

# Update Footer Count
if ($finalContent -match '(?s)(<div class="slide-number".*?>).*?(</div>)') {
    $finalContent = $finalContent -replace '(?s)(<div class="slide-number".*?>).*?(</div>)', "`$1 1 / $slideCount `$2"
}

[System.IO.File]::WriteAllText("index.html", $finalContent, [System.Text.Encoding]::UTF8)

"Total Slides: $slideCount" | Out-File $logFile -Append
