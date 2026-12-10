#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPOSITORY_ROOT="$(cd "$SCRIPT_DIR/../../.." && pwd)"
BUILD_DIR="$(mktemp -d)"
trap 'rm -rf "$BUILD_DIR"' EXIT
CXX="${CXX:-c++}"
CXXFLAGS=(-std=c++17 -O2 -Wall -Wextra -pedantic)

"$CXX" "${CXXFLAGS[@]}" \
  -I "$REPOSITORY_ROOT/firmware/modo_3/control_adaptativo_emg" \
  "$SCRIPT_DIR/pruebas_unitarias.cpp" \
  -o "$BUILD_DIR/pruebas_unitarias"
"$BUILD_DIR/pruebas_unitarias"

"$CXX" "${CXXFLAGS[@]}" \
  -DCONTROL_ADAPTATIVO_MONITOREAR_LO=1 \
  -I "$SCRIPT_DIR/simulador_esp32" \
  -I "$REPOSITORY_ROOT/firmware/modo_3/control_adaptativo_emg" \
  "$SCRIPT_DIR/prueba_sketch.cpp" \
  -o "$BUILD_DIR/prueba_sketch"
"$BUILD_DIR/prueba_sketch"
