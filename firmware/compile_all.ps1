param(
    [string]$Fqbn = "esp32:esp32:esp32"
)

$ErrorActionPreference = "Stop"
$firmwareRoot = $PSScriptRoot
$sketches = @(
    "modo_1/emg_grabar_v3",
    "modo_1/emg_ad8232_diagnostic",
    "modo_1/emg_grabar_text_protocol",
    "modo_3/apertura_cierre_original",
    "modo_3/control_multigesto",
    "modo_3/control_adaptativo_emg"
)

foreach ($relative in $sketches) {
    $path = Join-Path $firmwareRoot $relative
    Write-Host "Compiling $relative for $Fqbn"
    & arduino-cli compile --fqbn $Fqbn $path
    if ($LASTEXITCODE -ne 0) {
        throw "Compilation failed for $relative with exit code $LASTEXITCODE"
    }
}

Write-Host "All six maintained firmware sketches compiled."
