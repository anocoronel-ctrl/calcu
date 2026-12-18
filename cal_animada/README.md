# Calculadora Animada

Calculadora con interfaz y personaje animados, creada con Python, Kivy y KivyMD.

## Ejecutar en el ordenador

Se recomienda Python 3.10 o 3.11. Instala las dependencias y ejecuta la aplicación:

```powershell
python -m pip install -r requirements.txt
python main.py
```

## Crear el APK

El proyecto usa Buildozer para generar una versión Android de depuración. En Linux
con Java 17 y las dependencias de Buildozer instaladas:

```bash
python -m pip install buildozer==1.5.0 cython==0.29.36
buildozer android debug
```

El APK se genera dentro de `bin/`. La primera compilación descarga Android SDK/NDK
y puede tardar varios minutos.

## Crear el APK con GitHub Actions

Al subir cambios a la rama `main`, o al iniciar manualmente **Build Android APK**
desde la pestaña **Actions**, GitHub compila la aplicación. Al terminar, descarga
el archivo `calculadora-animada-apk` desde los artefactos de esa ejecución.

El APK se genera como compilación de depuración; no es una versión firmada para
publicación en Google Play.
