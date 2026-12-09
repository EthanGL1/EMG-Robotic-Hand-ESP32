param(
    [string]$Fqbn = "esp32:esp32:esp32"
)

$ErrorActionPreference = "Stop"
$firmwareRoot = $PSScriptRoot
$sketches = @(
    "mode1/emg_grabar_v3",
    "mode1/emg_ad8232_diagnostic",
    "mode1/emg_grabar_text_protocol",
    "mode3/collective_open_close_original",
    "mode3/multigesture_led_controller"
)

foreach ($relative in $sketches) {
    $path = Join-Path $firmwareRoot $relative
    Write-Host "Compiling $relative for $Fqbn"
    & arduino-cli compile --fqbn $Fqbn $path
    if ($LASTEXITCODE -ne 0) {
        throw "Compilation failed for $relative with exit code $LASTEXITCODE"
    }
}

Write-Host "All five maintained firmware sketches compiled."
