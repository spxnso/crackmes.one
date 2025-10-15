param(
  [switch]$Recreate
)
$root = Resolve-Path "$PSScriptRoot\..\.."
$venv = Join-Path $root ".venv"

if ($Recreate -and (Test-Path $venv)) {
  Write-Host "Removing existing venv..."
  Remove-Item -Recurse -Force $venv
}

if (-not (Test-Path $venv)) {
  Write-Host "Creating virtualenv..."
  python -m venv $venv
}

Write-Host "To activate: $venv\Scripts\Activate.ps1"

$req = Join-Path $root "requirements.txt"
if (Test-Path $req) {
  & "$venv\Scripts\python.exe" -m pip install -r $req
} else {
  Write-Host "No requirements.txt found."
}
