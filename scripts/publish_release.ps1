<#
.SYNOPSIS
    One-click release & OTA publisher for BlueOS-8T (uses GitHub CLI `gh`).

.EXAMPLE
    .\scripts\publish_release.ps1 -Tag v1.0-20261202 -ReleaseDir C:\Users\Japerz\Documents\Codes\BlueOS-8T\release
    .\scripts\publish_release.ps1 -Tag v1.0-20261202 -ReleaseDir C:\Users\Japerz\Documents\Codes\BlueOS-8T\release -DryRun
#>
param(
    [Parameter(Mandatory = $true)]
    [string]$Tag,

    [string]$ReleaseDir = "C:\Users\Japerz\Documents\Codes\BlueOS-8T\release",
    [string]$Repo = "Japerz12138/BlueOS-8T",
    [string]$Notes = "BlueOS 1.0 for OnePlus 8T (kebab)`n`nBased on BlueOS by m89wppy (https://github.com/m89wppy/BlueOS).",
    [switch]$AppendOta,
    [switch]$DryRun
)

$ErrorActionPreference = "Stop"
$RepoRoot = (Resolve-Path (Join-Path $PSScriptRoot "..")).Path

# 1. Locate newest BlueOS OTA ZIP
$ZipFile = Get-ChildItem -Path $ReleaseDir -Filter "BlueOS-*-kebab-*.zip" | Sort-Object LastWriteTime -Descending | Select-Object -First 1
if (-not $ZipFile) {
    throw "No BlueOS-*-kebab-*.zip found in $ReleaseDir"
}
Write-Host "Found OTA ZIP: $($ZipFile.FullName)"

# 2. Verify OTA ZIP integrity
python (Join-Path $RepoRoot "verify_ota.py") $ZipFile.FullName
if ($LASTEXITCODE -ne 0) { throw "verify_ota.py failed" }

# 3. Collect release assets
$Assets = @($ZipFile.FullName)
foreach ($extra in @("SHA256SUMS", "MGC-9.2-OP8T.xml", "recovery.img", "boot.img", "dtbo.img", "vbmeta.img", "vbmeta_system.img")) {
    $p = Join-Path $ReleaseDir $extra
    if (Test-Path $p) { $Assets += $p }
}
Write-Host "Assets to upload ($($Assets.Count)):"
$Assets | ForEach-Object { Write-Host "  - $(Split-Path $_ -Leaf)" }

# 4. Generate updates/kebab.json
$GenArgs = @(
    (Join-Path $RepoRoot "scripts\generate_ota_json.py"),
    "--zip", $ZipFile.FullName,
    "--tag", $Tag,
    "--repo", $Repo,
    "--out", (Join-Path $RepoRoot "updates\kebab.json")
)
if ($AppendOta) { $GenArgs += "--append" }
python @GenArgs
if ($LASTEXITCODE -ne 0) { throw "generate_ota_json.py failed" }

if ($DryRun) {
    Write-Host "`n[DryRun] Skipped GitHub Release upload and git push."
    exit 0
}

# 5. Check GitHub CLI `gh`
$GhCmd = Get-Command gh -ErrorAction SilentlyContinue
if (-not $GhCmd -and (Test-Path "C:\Program Files\GitHub CLI\gh.exe")) {
    $GhExe = "C:\Program Files\GitHub CLI\gh.exe"
} elseif ($GhCmd) {
    $GhExe = $GhCmd.Source
} else {
    throw "GitHub CLI (gh) is not installed. Install via: winget install GitHub.cli && gh auth login"
}

# 6. Create GitHub Release & upload assets
Write-Host "`nCreating GitHub Release $Tag on $Repo..."
& $GhExe release create $Tag $Assets --repo $Repo --title "BlueOS 1.0 ($Tag)" --notes $Notes
if ($LASTEXITCODE -ne 0) { throw "gh release create failed" }

# 7. Commit & push updated updates/kebab.json
Push-Location $RepoRoot
try {
    git add updates/kebab.json
    git commit -m "chore(ota): update kebab.json for $Tag"
    git push origin main
} finally {
    Pop-Location
}

Write-Host "`nDone! Release $Tag published and updates/kebab.json pushed."
