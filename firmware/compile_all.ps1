param(
    [string]$Fqbn = "esp32:esp32:esp32"
)

$ErrorActionPreference = "Stop"
$firmwareRoot = $PSScriptRoot
$sketches = @(
    "mode1/emg_grabar_v3",
    "mode3/v1_originalisimo/mano_abrir_cerrar",
    "mode3/v1_historico/mano_abrir_cerrar",
    "mode3/v2/mano_abrir_cerrar_v2",
    "mode3/v3_latency/mano_abrir_cerrar_v3_latency",
    "mode3/v4_baseline/mano_abrir_cerrar_v4_latency",
    "mode3/v5_candidate/mano_abrir_cerrar_v5_sensibilidad_candidato"
)

foreach ($relative in $sketches) {
    $path = Join-Path $firmwareRoot $relative
    Write-Host "Compiling $relative for $Fqbn"
    & arduino-cli compile --fqbn $Fqbn $path
    if ($LASTEXITCODE -ne 0) {
        throw "Compilation failed for $relative with exit code $LASTEXITCODE"
    }
}

Write-Host "All seven firmware sketches compiled."

