$ErrorActionPreference = "Stop"
$root = $PSScriptRoot
$dataDir = Join-Path $root "data"
$backupDir = Join-Path $root "backups\production"
$dbPath = Join-Path $dataDir "analyzer-production.sqlite3"

if (-not (Test-Path -LiteralPath $dbPath -PathType Leaf)) {
    throw "Production database not found. Run .\provision_production.ps1 first."
}
if (-not (Test-Path -LiteralPath $backupDir -PathType Container)) {
    throw "Production backup directory not found: $backupDir"
}

$dbUrlPath = $dbPath -replace "\\", "/"
$env:ANALYZER_ENV = "production"
$env:ANALYZER_DATABASE_URL = "sqlite:///$dbUrlPath"
$env:ANALYZER_BACKUP_DIR = $backupDir

Push-Location $root
try {
    python (Join-Path $root "run_app.py")
}
finally {
    Pop-Location
}
