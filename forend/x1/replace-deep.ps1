$files = Get-ChildItem -Path "src\pages" -Filter *.vue -Recurse
foreach ($file in $files) {
    $content = [System.IO.File]::ReadAllText($file.FullName, [System.Text.Encoding]::UTF8)
    if ($content.Contains('/deep/')) {
        $content = $content -replace '/deep/',':deep()'
        [System.IO.File]::WriteAllText($file.FullName, $content, (New-Object System.Text.UTF8Encoding $false))
        Write-Host "Fixed: $($file.Name)"
    }
}
Write-Host "Done!"
