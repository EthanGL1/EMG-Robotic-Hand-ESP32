// Vista en vivo de DOS modulos AD8232 (flexores y extensores) + ESP32, para colocar los electrodos
// Conexion (los dos modulos): 3.3V -> 3V3 (nunca 5V) | GND -> GND | SDN sin conectar
//   Flexores:   OUTPUT -> GPIO34 | LO+ -> GPIO32 | LO- -> GPIO33
//   Extensores: OUTPUT -> GPIO35 | LO+ -> GPIO18 | LO- -> GPIO19
//
// Serial Plotter a 115200 baudios:
//   flexores_mV y extensores_mV: envolvente (actividad) de cada musculo
//   umbral_flex y umbral_ext:    umbrales fijos (ajustalos abajo mirando el plotter)
//   orden: +200 = cerrar (solo flexores), -200 = abrir (solo extensores), 0 = nada o los dos a la vez
//   electrodo_suelto: 300 si algun electrodo de cualquiera de los dos modulos esta despegado
// Al cerrar el puno debe subir sobre todo flexores_mV; al abrir y estirar los dedos, extensores_mV.

const int N = 2;                         // 0 = flexores, 1 = extensores
const int PIN_EMG[N] = {34, 35};
const int PIN_LOP[N] = {32, 18};         // LO+ (electrodo suelto)
const int PIN_LOM[N] = {33, 19};         // LO-
float UMBRAL[N] = {150, 150};            // mV. Ajusta cada uno: entre el reposo y la contraccion

float base[N], env[N];                   // nivel medio y envolvente de cada canal
bool  activo[N] = {false, false};
uint32_t t = 0;
int n = 0;

void setup() {
  Serial.begin(115200);
  analogReadResolution(12);
  for (int c = 0; c < N; c++) {
    pinMode(PIN_LOP[c], INPUT_PULLDOWN);  // si no conectas LO+/LO-, se leen como 0
    pinMode(PIN_LOM[c], INPUT_PULLDOWN);
    analogSetPinAttenuation(PIN_EMG[c], ADC_11db);
    base[c] = analogReadMilliVolts(PIN_EMG[c]);
    env[c] = 0;
  }
  t = micros();
}

void loop() {
  if ((int32_t)(micros() - t) < 0) return;  // 1 muestra de cada canal cada 1 ms (1000 Hz)
  t += 1000;

  for (int c = 0; c < N; c++) {
    float x = analogReadMilliVolts(PIN_EMG[c]);
    base[c] += (x - base[c]) * 0.002f;      // sigue el nivel medio (unos 0.5 s)
    env[c]  += (fabsf(x - base[c]) - env[c]) * 0.01f;   // rectifica y suaviza (unos 0.1 s)
    if (!activo[c] && env[c] > UMBRAL[c])        activo[c] = true;    // histeresis
    if (activo[c]  && env[c] < 0.7f * UMBRAL[c]) activo[c] = false;
  }

  if (++n >= 10) {                          // 100 datos por segundo al Serial Plotter
    n = 0;
    bool suelto = false;
    for (int c = 0; c < N; c++) suelto = suelto || digitalRead(PIN_LOP[c]) || digitalRead(PIN_LOM[c]);
    int orden = 0;
    if (activo[0] && !activo[1]) orden = 200;     // cerrar
    if (activo[1] && !activo[0]) orden = -200;    // abrir
    Serial.print("flexores_mV:");       Serial.print(env[0], 0);
    Serial.print(",extensores_mV:");    Serial.print(env[1], 0);
    Serial.print(",umbral_flex:");      Serial.print(UMBRAL[0], 0);
    Serial.print(",umbral_ext:");       Serial.print(UMBRAL[1], 0);
    Serial.print(",orden:");            Serial.print(orden);
    Serial.print(",electrodo_suelto:"); Serial.println(suelto ? 300 : 0);
  }
}
