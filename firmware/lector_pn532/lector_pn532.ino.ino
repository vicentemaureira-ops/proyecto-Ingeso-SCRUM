#include <Adafruit_PN532.h>

// 1. Crear el objeto (usando SPI en el pin 5)
Adafruit_PN532 nfc(5);

bool tarjetaPresente = false;

void setup() {
  Serial.begin(115200);

  nfc.begin();      // 2. Iniciar comunicación
  nfc.SAMConfig();  // 3. Habilitar lectura de tarjetas
}

void loop() {
  uint8_t uid[7]; //Arreglo para guarda ID
  uint8_t uidLength;  //Variable donde se guarda el tamaño de la ID

  // El 100 (ms) permite que la función devuelva false cuando no hay tarjeta
  bool hayTarjeta = nfc.readPassiveTargetID(PN532_MIFARE_ISO14443A, uid, &uidLength, 100);

  if (hayTarjeta) {
    // Solo imprime si en la vuelta anterior NO había tarjeta
    if (!tarjetaPresente) {
      nfc.PrintHex(uid, uidLength);  // Escribir ID por monitor serial
      tarjetaPresente = true;        // Marcamos que la tarjeta ya fue leída
    }
  } else {
    // Si no detectó nada, significa que la persona retiró la credencial
    tarjetaPresente = false;         // Volvemos a habilitar la lectura
  }
}