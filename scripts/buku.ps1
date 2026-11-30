param(
    [Parameter(Position=0)][ValidateSet('prepare','build','search','page','status')][string]$Action = 'status',
    [Parameter(Position=1)][string]$Query,
    [string]$Grade,
    [string]$Book,
    [int]$Page = 1,
    [int]$Limit = 5
)
$bookPython = Join-Path $env:APPDATA 'uv\tools\graphifyy\Scripts\python.exe'
$ErrorActionPreference = 'Stop'
$bookRoot = Split-Path $PSScriptRoot -Parent
if (-not (Test-Path -LiteralPath $bookPython)) { throw 'Graphify belum terpasang. Baca dokumentasi/PANDUAN_INDEKS_BUKU.md.' }
switch ($Action) {
    'prepare' { & $bookPython (Join-Path $PSScriptRoot 'indeks_buku.py') prepare }
    'build' {
        & $bookPython (Join-Path $PSScriptRoot 'bangun_graf_buku.py')
        if ($LASTEXITCODE -ne 0) { throw 'Pembangunan graf gagal; periksa fragmen semantik.' }
        Push-Location $bookRoot
        try { & $bookPython -m graphify export html } finally { Pop-Location }
    }
    'search' {
        if (-not $Query) { throw 'Isi kata pencarian.' }
        $bookArguments = @((Join-Path $PSScriptRoot 'indeks_buku.py'), 'search', $Query, '--limit', $Limit)
        if ($Grade) { $bookArguments += @('--grade', $Grade) }
        if ($Book) { $bookArguments += @('--book', $Book) }
        & $bookPython @bookArguments
    }
    'page' {
        if (-not $Book) { throw 'Isi -Book dengan ID dari katalog-buku.json.' }
        & $bookPython (Join-Path $PSScriptRoot 'indeks_buku.py') page $Book $Page
    }
    'status' { Get-Content (Join-Path $bookRoot 'graphify-out\update-status.json') -Encoding utf8; return }
}
if ($LASTEXITCODE -ne 0) { throw "Perintah gagal: $LASTEXITCODE" }
