#include <ESP32Servo.h>

Servo pulgar;
Servo indice;
Servo medio;
Servo anular;
Servo menique;

// Posiciones angulares
int abierto = 0;
int cerrado = 180;

void setup() {
  Serial.begin(115200);

  // Frecuencia PWM
  pulgar.setPeriodHertz(50);
  indice.setPeriodHertz(50);
  medio.setPeriodHertz(50);
  anular.setPeriodHertz(50);
  menique.setPeriodHertz(50);

  // Pines de los servomotores
  pulgar.attach(23);
  indice.attach(22);
  medio.attach(21);
  anular.attach(19);
  menique.attach(18);
}

void loop() {

  // Abrir mano
  pulgar.write(abierto);
  indice.write(abierto);
  medio.write(abierto);
  anular.write(abierto);
  menique.write(abierto);

  Serial.println("Mano abierta");
  delay(3000);

  // Cerrar mano
  pulgar.write(cerrado);
  indice.write(cerrado);
  medio.write(cerrado);
  anular.write(cerrado);
  menique.write(cerrado);

  Serial.println("Mano cerrada");
  delay(3000);
}
