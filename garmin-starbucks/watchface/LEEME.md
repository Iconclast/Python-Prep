# Green Diver: esfera para Forerunner 265

Esfera analógica de bisel verde con agujas que se mueven, fecha real y modo
de pantalla siempre activa (AMOLED).

## Compilar (una sola vez, en una computadora)
1. Instala **VS Code** y la extensión **Monkey C** (de Garmin).
2. Instala el **Connect IQ SDK Manager**
   (developer.garmin.com/connect-iq/sdk), inicia sesión con tu cuenta Garmin,
   descarga el SDK más reciente y el dispositivo **Forerunner 265**.
3. En VS Code: `Ctrl/Cmd+Shift+P` → **Monkey C: Generate a Developer Key**.
4. Abre esta carpeta (`watchface/`) en VS Code.
5. `Ctrl/Cmd+Shift+P` → **Monkey C: Build for Device** → elige `fr265`.
   Se genera un archivo `.prg`.
   (Opcional: **Run** abre el simulador para verla antes).

## Instalar en el reloj
1. Conecta el reloj a la computadora con su cable USB.
   - En Mac usa **OpenMTP** (gratis) para ver los archivos del reloj.
2. Copia el `.prg` a la carpeta **GARMIN/APPS** del reloj.
3. Desconéctalo. En el reloj: mantén **UP** → **Esfera** → elige **Green Diver**.

> Desde el iPhone no se pueden instalar esferas propias; Garmin solo lo
> permite por USB o publicándola en la tienda Connect IQ.

## Cambiar el diseño
Edita `../generar_esfera.py` y ejecútalo (`python3 generar_esfera.py`):
regenera `resources/drawables/background.png`. Las agujas y la fecha están en
`source/StarbucksView.mc`.
