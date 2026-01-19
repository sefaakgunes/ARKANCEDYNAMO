
$logFile = "fix_ids.ps1.log"
"Starting fix_ids..." | Out-File $logFile

$content = [System.IO.File]::ReadAllText("index.html", [System.Text.Encoding]::UTF8)

# Regex to find all section tags
# We use [regex] class to replace
$pattern = '(<section class="slide"|<section class="slide active")\s+id="slide-\d+"'
$matches = [regex]::Matches($content, $pattern)

$start = 0
$sb = [System.Text.StringBuilder]::new()
$counter = 1

foreach ($m in $matches) {
    # Append text before the match
    $null = $sb.Append($content.Substring($start, $m.Index - $start))
    
    # Create new tag with correct ID
    # Keep "active" class if present in the matched string
    if ($m.Value -match "active") {
        $newTag = '<section class="slide active" id="slide-' + $counter + '"'
    }
    else {
        $newTag = '<section class="slide" id="slide-' + $counter + '"'
    }
    
    $null = $sb.Append($newTag)
    
    $start = $m.Index + $m.Length
    $counter++
}

# Append remaining text
$null = $sb.Append($content.Substring($start))
$finalContent = $sb.ToString()

# Update Footer Count
if ($finalContent -match '(?s)(<div class="slide-number".*?>).*?(</div>)') {
    # Replace X / Y with X / (Count - 1) because counter increments one last time
    $total = $counter - 1
    $finalContent = $finalContent -replace '(?s)(<div class="slide-number".*?>).*?(</div>)', "`$1 1 / $total `$2"
}

[System.IO.File]::WriteAllText("index.html", $finalContent, [System.Text.Encoding]::UTF8)
"Fixed IDs up to count: $($counter - 1)" | Out-File $logFile -Append
