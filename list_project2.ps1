$dirs = Get-ChildItem 'F:\26dan' -Directory -ErrorAction SilentlyContinue
foreach ($d in $dirs) {
    $nameBytes = [System.Text.Encoding]::UTF8.GetBytes($d.Name)
    $hexName = [BitConverter]::ToString($nameBytes)
    $decoded = [System.Text.Encoding]::UTF8.GetString($nameBytes)
    if ($hexName -like '*E7-AE-A1-E7-90-86*') {
        Write-Host "FOUND_TARGET: $($d.FullName)"
        $children = Get-ChildItem $d.FullName -ErrorAction SilentlyContinue
        foreach ($c in $children) {
            $cBytes = [System.Text.Encoding]::UTF8.GetBytes($c.Name)
            $cHex = [BitConverter]::ToString($cBytes)
            $cType = if ($c.PSIsContainer) { "DIR" } else { "FILE($($c.Length)b)" }
            Write-Host "  $cType | $cHex"
        }
    }
}
