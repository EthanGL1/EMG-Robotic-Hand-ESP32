// mano_emg_1servo.ino - Mano robotica controlada por EMG (AD8232 + ESP32), version de prueba con UN servo
//
// Libreria necesaria: ESP32Servo  (Arduino IDE -> Herramientas -> Administrar bibliotecas -> buscar "ESP32Servo")
//
// Conexion:
//   AD8232 flexores:  3.3V -> 3V3 | GND -> GND | OUTPUT -> GPIO34 | LO+ -> GPIO32 | LO- -> GPIO33
//   AD8232 extensores: 3.3V -> 3V3 | GND -> GND | OUTPUT -> GPIO35 | LO+ -> GPIO18 | LO- -> GPIO19
//   SDN de los dos modulos: sin conectar (si lo llevas a GND, ese modulo se apaga).
//   Servo:  amarillo (senal) -> GPIO23 | rojo (+) y cafe (-): ver abajo
//           rojo (+) -> BATERIA DEL SERVO (5-6 V) | marron/negro (-) -> GND comun con el ESP32
//   NUNCA alimentes los servos desde el ESP32 ni con un adaptador de pared.
//
// Uso:
//   1) Al encender hace la calibracion (mensajes en el Monitor Serie, 115200 baudios):
//      7 s relajado, 3 s cerrando el puno lo mas fuerte que puedas y, con dos canales,
//      3 s abriendo y estirando los dedos lo mas fuerte que puedas.
//   2) Despues la mano se cierra segun tu actividad. Envia 'c' por el Monitor Serie para recalibrar.
//   3) Boton BOOT del ESP32 = parada de emergencia (suelta los servos). Pulsalo otra vez para reanudar.
//   4) Serial Plotter: flex_pct (actividad, % de la contraccion maxima), umbral_pct, ext_pct y umbral_ext_pct
//      (con dos canales), cierre_pct, estado_x10.
//   Con dos canales: los flexores cierran, los extensores abren (mas rapido cuanto mas fuerte) y en reposo
//   la mano se queda donde esta. Si los dos se activan a la vez, no se mueve (anti-cocontraccion).

#include <ESP32Servo.h>

// =============================== Configuracion ===============================
const bool DOS_CANALES = true;           // false si solo tienes el sensor de flexores
const int  PIN_FLEX = 34;                // OUTPUT del AD8232 de flexores (ADC1)
const int  PIN_EXT  = 35;                // OUTPUT del AD8232 de extensores
const int  PIN_LOP  = 32, PIN_LOM = 33;  // electrodo suelto (AD8232 de flexores)
const int  PIN_LOP2 = 18, PIN_LOM2 = 19; // electrodo suelto (AD8232 de extensores)
const int  PIN_BOTON = 0;                // boton BOOT: parada de emergencia
const int  N_SERVOS = 1;                // un solo servo por ahora
const int  PIN_SERVO[N_SERVOS]   = {23};    // senal del servo (cable amarillo)
const int  ANG_ABIERTO[N_SERVOS] = {150};   // angulo con la mano abierta (ajustalo; evita 0 y 180: los topes hacen zumbar el servo)
const int  ANG_CERRADO[N_SERVOS] = {30};    // angulo con la mano cerrada: al contraer gira hacia la izquierda
                                            // (si gira al lado contrario, intercambia estos dos valores)

const float K_UMBRAL   = 3.0f;     // umbral = reposo + 3 desviaciones estandar del reposo...
const float UMBRAL_MIN = 0.08f;    // ...pero nunca menos de 8 % de la contraccion maxima
const float ACT_LLENO  = 0.60f;    // con 60 % de la contraccion maxima la mano queda cerrada del todo
const float PASO_MAX   = 0.02f;    // maximo cambio de cierre cada 10 ms (de abierta a cerrada en 0.5 s)
const uint32_t T_MAX_ACTIVO = 15000;  // tiempo limite: actividad continua de mas de 15 s -> abre y espera reposo
const float ADAPT = 0.001f;        // adaptacion del reposo mientras descansas (unos 10 s)

// =============================== Variables ===============================
struct Canal {
  int pin;
  float base, env;        // nivel medio y envolvente (mV)
  float rep, rep_var;     // media y varianza de la envolvente en reposo (mV)
  float mvc;              // envolvente en la contraccion maxima (mV)
  float act, umbral;      // actividad y umbral normalizados (0 = reposo, 1 = contraccion maxima)
};
Canal flex, ext;

enum Estado { REPOSO = 0, ACTIVO = 1, ESPERA_REPOSO = 2, SIN_ELECTRODO = 3, PARADA = 4, COCONTRACCION = 5, CALIBRANDO = 6 };
Estado estado = CALIBRANDO;
Servo servos[N_SERVOS];
int ultimo_ang[N_SERVOS];   // ultimo angulo enviado a cada servo
float cierre = 0;            // 0 = mano abierta, 1 = mano cerrada
uint32_t t_muestra, t_activo = 0, t_suelto = 0;
bool parada = false;
int ciclo = 0, ciclo_impresion = 0;

// =============================== Senal ===============================
void muestrear(Canal &c) {
  float x = analogReadMilliVolts(c.pin);
  c.base += (x - c.base) * 0.002f;                   // nivel medio (unos 0.5 s)
  c.env  += (fabsf(x - c.base) - c.env) * 0.01f;     // rectifica y suaviza (unos 0.1 s)
}

void tick_1ms() {                                   // una muestra por canal cada 1 ms
  while ((int32_t)(micros() - t_muestra) < 0) {}
  t_muestra += 1000;
  muestrear(flex);
  if (DOS_CANALES) muestrear(ext);
}

void normalizar(Canal &c) {
  float rango = fmaxf(c.mvc - c.rep, 1.0f);
  c.act = (c.env - c.rep) / rango;
  c.umbral = fmaxf(UMBRAL_MIN, K_UMBRAL * sqrtf(c.rep_var) / rango);
}

void adaptar_reposo(Canal &c) {                     // umbral adaptativo: solo se llama en reposo
  float d = c.env - c.rep;
  c.rep += d * ADAPT;
  c.rep_var += (d * d - c.rep_var) * ADAPT;
}

// =============================== Servos ===============================
void conectar_servos() {
  for (int i = 0; i < N_SERVOS; i++) {
    servos[i].setPeriodHertz(50);
    servos[i].attach(PIN_SERVO[i], 500, 2400);
    ultimo_ang[i] = -1;                             // obliga a enviar el angulo al reconectar
  }
}

void mover_servos() {                               // zona muerta: solo mueve si el cambio es de 2 grados o mas
  for (int i = 0; i < N_SERVOS; i++) {
    int ang = ANG_ABIERTO[i] + (int)roundf(cierre * (ANG_CERRADO[i] - ANG_ABIERTO[i]));
    bool extremo = (ang == ANG_ABIERTO[i] || ang == ANG_CERRADO[i]);
    if (ultimo_ang[i] < 0 || abs(ang - ultimo_ang[i]) >= 2 || (extremo && ang != ultimo_ang[i])) {
      servos[i].write(ang);
      ultimo_ang[i] = ang;
    }
  }
}

// =============================== Calibracion ===============================
void medir_reposo(Canal &c, float suma, float suma2, int n) {
  c.rep = suma / n;
  c.rep_var = fmaxf(suma2 / n - c.rep * c.rep, 0.01f);
}

float medir_maximo(Canal &c, const char *instruccion) {
  Serial.println(instruccion);
  for (int s = 3; s >= 1; s--) {                    // cuenta regresiva de 3 s
    Serial.printf("   %d...\n", s);
    for (int i = 0; i < 1000; i++) tick_1ms();
  }
  Serial.println("   >>> YA, FUERTE (3 s) <<<");
  static float v[300];
  for (int i = 0; i < 3000; i++) { tick_1ms(); if (i % 10 == 0) v[i / 10] = c.env; }
  for (int i = 1; i < 300; i++) {                   // ordena (insercion) y toma el percentil 90
    float x = v[i]; int j = i - 1;
    while (j >= 0 && v[j] > x) { v[j + 1] = v[j]; j--; }
    v[j + 1] = x;
  }
  Serial.println("   Relaja.");
  for (int i = 0; i < 2000; i++) tick_1ms();
  return v[269];
}

void calibrar() {
  estado = CALIBRANDO;
  Serial.println("\n=== CALIBRACION ===");
  Serial.println("Relaja la mano y no la muevas (7 s)...");
  for (int i = 0; i < 2000; i++) tick_1ms();       // 2 s para que se estabilicen los filtros
  float sf = 0, sf2 = 0, se = 0, se2 = 0; int n = 0;
  for (int i = 0; i < 5000; i++) {
    tick_1ms();
    if (i % 10 == 0) { sf += flex.env; sf2 += flex.env * flex.env; se += ext.env; se2 += ext.env * ext.env; n++; }
  }
  medir_reposo(flex, sf, sf2, n);
  if (DOS_CANALES) medir_reposo(ext, se, se2, n);
  flex.mvc = medir_maximo(flex, "Ahora CIERRA EL PUNO lo mas fuerte que puedas.");
  if (DOS_CANALES) ext.mvc = medir_maximo(ext, "Ahora ABRE Y ESTIRA LOS DEDOS lo mas fuerte que puedas.");

  normalizar(flex);
  Serial.printf("Flexores: reposo %.1f mV, maximo %.1f mV, umbral %.0f %%\n", flex.rep, flex.mvc, flex.umbral * 100);
  bool dudosa = flex.mvc < flex.rep + 5 * sqrtf(flex.rep_var);
  if (DOS_CANALES) {
    normalizar(ext);
    Serial.printf("Extensores: reposo %.1f mV, maximo %.1f mV, umbral %.0f %%\n", ext.rep, ext.mvc, ext.umbral * 100);
    dudosa = dudosa || ext.mvc < ext.rep + 5 * sqrtf(ext.rep_var);
  }
  if (dudosa) Serial.println("OJO: la contraccion casi no se distingue del reposo. Revisa los electrodos y envia 'c' para repetir.");
  Serial.println("Listo. Abre el Serial Plotter para ver la actividad.\n");
  estado = REPOSO;
}

// =============================== Control ===============================
void control_un_canal(float &objetivo) {           // control proporcional con un canal
  float a = flex.act, u = flex.umbral;
  switch (estado) {
    case ACTIVO:
      objetivo = constrain((a - u) / fmaxf(ACT_LLENO - u, 0.05f), 0.0f, 1.0f);
      if (a < 0.7f * u) estado = REPOSO;                                         // histeresis
      else if (millis() - t_activo > T_MAX_ACTIVO) estado = ESPERA_REPOSO;       // tiempo limite
      break;
    case ESPERA_REPOSO:                                                          // abre y espera que relajes
      objetivo = 0;
      if (a < 0.7f * u) estado = REPOSO;
      break;
    default:                                                                     // REPOSO
      estado = REPOSO;
      objetivo = 0;
      adaptar_reposo(flex);
      if (a > u) { estado = ACTIVO; t_activo = millis(); }
  }
}

void control_dos_canales(float &objetivo) {        // flexores cierran, extensores abren
  bool f = flex.act > flex.umbral, e = ext.act > ext.umbral;
  if (!f && !e) {                                   // nadie activo: la mano se queda donde esta
    estado = REPOSO;                                // al relajar tambien sale del tiempo limite
    adaptar_reposo(flex); adaptar_reposo(ext);
    return;
  }
  if (estado == REPOSO) t_activo = millis();
  if (estado == ESPERA_REPOSO) return;              // tras el tiempo limite: quieta hasta que relajes
  if (millis() - t_activo > T_MAX_ACTIVO) { estado = ESPERA_REPOSO; return; }
  if (f && e) { estado = COCONTRACCION; return; }   // anti-cocontraccion: los dos activos -> no se mueve
  estado = ACTIVO;
  if (f) objetivo = cierre + PASO_MAX * constrain((flex.act - flex.umbral) / fmaxf(ACT_LLENO - flex.umbral, 0.05f), 0.2f, 1.0f);
  if (e) objetivo = cierre - PASO_MAX * constrain((ext.act - ext.umbral) / fmaxf(ACT_LLENO - ext.umbral, 0.05f), 0.2f, 1.0f);
  objetivo = constrain(objetivo, 0.0f, 1.0f);
}

void leer_boton() {                                 // BOOT: parada de emergencia
  static int previo = HIGH;
  static uint32_t t_cambio = 0;
  int ahora = digitalRead(PIN_BOTON);
  if (ahora != previo && millis() - t_cambio > 50) {
    t_cambio = millis();
    previo = ahora;
    if (ahora == LOW) {
      parada = !parada;
      if (parada) { for (int i = 0; i < N_SERVOS; i++) servos[i].detach(); estado = PARADA; }
      else { conectar_servos(); estado = REPOSO; }
    }
  }
}

void imprimir() {
  Serial.print("flex_pct:");     Serial.print(flex.act * 100, 0);
  Serial.print(",umbral_pct:");  Serial.print(flex.umbral * 100, 0);
  if (DOS_CANALES) {
    Serial.print(",ext_pct:");        Serial.print(ext.act * 100, 0);
    Serial.print(",umbral_ext_pct:"); Serial.print(ext.umbral * 100, 0);
  }
  Serial.print(",cierre_pct:");  Serial.print(cierre * 100, 0);
  Serial.print(",estado_x10:");  Serial.println((int)estado * 10);
}

// =============================== Programa ===============================
void setup() {
  Serial.begin(115200);
  pinMode(PIN_LOP, INPUT_PULLDOWN);
  pinMode(PIN_LOM, INPUT_PULLDOWN);
  pinMode(PIN_LOP2, INPUT_PULLDOWN);              // si no conectas LO+/LO-, se leen como 0
  pinMode(PIN_LOM2, INPUT_PULLDOWN);
  pinMode(PIN_BOTON, INPUT_PULLUP);
  analogReadResolution(12);
  analogSetPinAttenuation(PIN_FLEX, ADC_11db);
  analogSetPinAttenuation(PIN_EXT, ADC_11db);
  flex = {PIN_FLEX, 0, 0, 0, 1, 1, 0, 0.1f};
  ext  = {PIN_EXT,  0, 0, 0, 1, 1, 0, 0.1f};
  flex.base = analogReadMilliVolts(PIN_FLEX);
  ext.base  = analogReadMilliVolts(PIN_EXT);
  ESP32PWM::allocateTimer(0); ESP32PWM::allocateTimer(1);
  ESP32PWM::allocateTimer(2); ESP32PWM::allocateTimer(3);
  conectar_servos();
  mover_servos();                                   // empieza con la mano abierta
  delay(1000);
  t_muestra = micros();
  calibrar();
}

void loop() {
  tick_1ms();
  if (++ciclo < 10) return;                         // el control corre cada 10 ms (100 Hz)
  ciclo = 0;

  if (Serial.available()) {
    char ch = Serial.read();
    if (ch == 'c' || ch == 'C') { calibrar(); return; }
  }
  leer_boton();
  if (!parada) {
    normalizar(flex);
    if (DOS_CANALES) normalizar(ext);

    bool suelto = digitalRead(PIN_LOP) || digitalRead(PIN_LOM);
    if (DOS_CANALES) suelto = suelto || digitalRead(PIN_LOP2) || digitalRead(PIN_LOM2);
    if (suelto) t_suelto = millis();
    bool electrodos_ok = (t_suelto == 0) || (millis() - t_suelto > 2000);

    float objetivo = cierre;
    if (!electrodos_ok) {                           // electrodo suelto: abre y no obedece
      estado = SIN_ELECTRODO;
      objetivo = 0;
    } else {
      if (estado == SIN_ELECTRODO) estado = REPOSO;
      if (DOS_CANALES) control_dos_canales(objetivo);
      else control_un_canal(objetivo);
    }
    cierre += constrain(objetivo - cierre, -PASO_MAX, PASO_MAX);   // movimiento suave
    mover_servos();
  }
  if (++ciclo_impresion >= 2) { ciclo_impresion = 0; imprimir(); }   // 50 datos por segundo
}
