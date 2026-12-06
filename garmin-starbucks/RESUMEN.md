# Resumen: esfera "Green Diver" para Garmin Forerunner 265

## Contexto
- Reloj: **Garmin Forerunner 265** (pantalla AMOLED redonda de 416×416).
- Teléfono: iPhone. Durante días el reloj no se conectaba por Bluetooth
  (lo encontraba, pero fallaba al conectar y el reloj decía "Esperando").
  Ya se volvió a conectar.
- Objetivo: una esfera estilo reloj de buceo de lujo con **bisel verde y
  esfera negra** (el estilo que se conoce como "Starbucks"). Es un homenaje
  sin logos ni nombres de marca.

## Lo que ya está hecho
Todo está en el repo `iconclast/python-prep`, rama
**`claude/garmin-iphone-connection-p5djnj`**, carpeta `garmin-starbucks/`:

| Archivo | Qué es |
|---|---|
| `generar_esfera.py` | Script de Python (usa Pillow) que dibuja la esfera y genera todas las imágenes |
| `fondo_starbucks.png` | Esfera sin agujas, 416×416 (para la app Face It) |
| `preview_starbucks.png` | Vista previa con agujas a las 10:10 |
| `watchface/` | **Proyecto Connect IQ** (Monkey C) con la esfera real |
| `watchface/LEEME.md` | Pasos para compilar e instalar |

### La esfera Connect IQ (`watchface/`)
- `manifest.xml`: tipo watchface, producto `fr265`, nombre "Green Diver".
- `source/StarbucksView.mc`:
  - dibuja el fondo (`resources/drawables/background.png`);
  - dibuja en vivo la **fecha** en la ventana de las 3 y las **agujas**
    (horaria tipo Mercedes, minutero tipo espada y segundero con punto luminoso);
  - tiene **modo de pantalla siempre activa**: dibujo mínimo que se mueve 4 px
    cada minuto para proteger la pantalla AMOLED.
- `source/StarbucksApp.mc`: el punto de entrada de la app.

**⚠️ Todavía no se ha compilado ni probado.** El entorno en la nube donde se
escribió no podía acceder al SDK de Garmin. Puede que haya que corregir
errores de compilación.

## Lo que falta (en la Mac)
1. Clonar el repo y cambiar a la rama:
   ```bash
   git clone https://github.com/iconclast/python-prep.git
   cd python-prep
   git checkout claude/garmin-iphone-connection-p5djnj
   ```
2. Instalar **VS Code** y la extensión **Monkey C** (de Garmin).
3. Instalar el **Connect IQ SDK Manager**, iniciar sesión con la cuenta Garmin
   y descargar el SDK más reciente y el dispositivo **Forerunner 265**.
4. En VS Code: **Monkey C: Generate a Developer Key**.
5. Abrir `garmin-starbucks/watchface/`. Probarla con **Run** (simulador) y
   luego usar **Build for Device → fr265** para generar el `.prg`.
6. Instalar **OpenMTP** (en Mac hace falta para ver los archivos del reloj),
   conectar el reloj por USB y copiar el `.prg` a **GARMIN/APPS**.
7. En el reloj: mantener **UP → Esfera → Green Diver**.

**Alternativa rápida, sin compilar:** usar `fondo_starbucks.png` en la app
**Face It** (dentro de Connect IQ en el iPhone) con hora analógica. En ese
caso la fecha que se ve es fija, porque es parte de la imagen.

## Prompt para Claude Code en la Mac
> Estoy en el repo python-prep, rama `claude/garmin-iphone-connection-p5djnj`.
> Lee `garmin-starbucks/RESUMEN.md`. Quiero compilar la esfera Connect IQ de
> `garmin-starbucks/watchface/` para mi Forerunner 265, corregir los errores de
> compilación que salgan, probarla en el simulador e instalarla en el reloj
> conectado por USB (copiar el `.prg` a GARMIN/APPS).
