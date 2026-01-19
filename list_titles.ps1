
$content = [System.IO.File]::ReadAllText("index.html", [System.Text.Encoding]::UTF8)
$parts = $content -split '<section class="slide"'
$results = @()
foreach ($p in $parts) {
    if ($p -match 'id="slide-(\d+)"') {
        $id = $matches[1]
        $title = "No Title"
        if ($p -match '<h[12][^>]*?>(.*?)</h[12]>') {
            $title = $matches[1] -replace '<[^>]*?>', ''
        }
        $results += "$id" + ": " + "$title"
    }
}
$results | Out-File "list_titles_log.txt"
