$path = 'F:\26dan\管理系统二开'
$items = Get-ChildItem $path -ErrorAction SilentlyContinue
foreach ($item in $items) {
    $type = if ($item.PSIsContainer) { "DIR" } else { "FILE" }
    $size = if (-not $item.PSIsContainer) { "$($item.Length) bytes" } else { "" }
    $nameBytes = [System.Text.Encoding]::UTF8.GetBytes($item.Name)
    $hexName = [BitConverter]::ToString($nameBytes)
    Write-Host "$type | HEX:$hexName | SIZE:$size"
}
