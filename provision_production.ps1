$ErrorActionPreference = "Stop"
$root = $PSScriptRoot
$dataDir = Join-Path $root "data"
$backupDir = Join-Path $root "backups\production"
New-Item -ItemType Directory -Force -Path $dataDir, $backupDir | Out-Null

$dbPath = Join-Path $dataDir "analyzer-production.sqlite3"
$dbUrlPath = $dbPath -replace "\\", "/"
$env:ANALYZER_ENV = "production"
$env:ANALYZER_DATABASE_URL = "sqlite:///$dbUrlPath"
$env:ANALYZER_BACKUP_DIR = $backupDir

Push-Location $root
try {
    python -m src.scripts.init_production_db --confirm-create-production-database
    if ($LASTEXITCODE -ne 0) {
        throw "Production database provisioning failed with exit code $LASTEXITCODE"
    }
}
finally {
    Pop-Location
}
