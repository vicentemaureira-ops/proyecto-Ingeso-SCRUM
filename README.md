## Funcion del software
El siguiente software se encarga de generar un sistema de registro de asistencia y prestamos de materiales para profesores y académicos
mediante una credencial universitaria y un sensor de RDIF/NFC modelo PN532 programado con una ESP32.
El sistema está compuesto por una pequeña base de datos donde se guardarán las ID's de las credenciales de las personas inscritas, otra
pequeña base de datos con la fecha/hora de cada ingreso/salida y otra con los materiales prestados y disponibles para prestar.
El sistema se visualizará mediante una simple interfaz creada en Streamlit. Se puede visualizar los registros de asistencia de las personas
y qué y a quien se le prestó cada material.


## Instalación del Software
Para instalar el software debe seguir las siguientes instrucciones:
1. Dirigirse al link del repositorio: https://github.com/vicentemaureira-ops/proyecto-Ingeso-SCRUM.git
2. Hacer clic en el botón verde "<> Code" y dar a "Download ZIP"
3. Una vez descargado el repositorio se debe descomprimir.
4. Abrir Visual Studio Code, dar clic en "File" y en "Open Folder". Seleccionar la carpeta descomprimida del repositorio.
5. Hacer clic derecho en el explorador de carpetas de Visual Studio Code y "Open in Integrated Terminal".
6. Ejecutar los siguientes comandos para instalar Streamlit:
    a. python -m venv venv
    b. venv\Scripts\activate     (para windows)
    c. pip install streamlit
7. Ejecutar el siguiente comando para instalar todas las librerías y dependencias usadas en el software:
    a. pip install -r requirements.txt
7. Finalmente ejecutar el Software con el comando: streamlit run app.py


## Definition of Done
Una historia está terminada cuando:

- [ ] Cumple todos sus criterios de aceptación
- [ ] Tiene pruebas unitarias y todas pasan
- [ ] Respeta la separación MVC
- [ ] No sube contraseñas ni datos personales
- [ ] Sus funciones tienen typing y docstring
- [ ] Un compañero revisó y aprobó el Pull Request
- [ ] Está fusionada en `main` y la app funciona