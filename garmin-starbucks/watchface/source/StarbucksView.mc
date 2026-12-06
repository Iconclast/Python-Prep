import Toybox.Graphics;
import Toybox.Lang;
import Toybox.Math;
import Toybox.System;
import Toybox.Time;
import Toybox.Time.Gregorian;
import Toybox.WatchUi;

// Esfera estilo buceo con bisel verde para Forerunner 265 (416x416 AMOLED).
// El fondo (bisel, índices, textos) es una imagen; agujas y fecha se dibujan en vivo.
class StarbucksView extends WatchUi.WatchFace {

    private const ACERO = 0xBEC0C4;
    private const LUME = 0xE2E6D6;
    private const GRIS_AOD = 0x8A8C90;

    private var _bg;
    private var _sleep = false;
    private var _cx = 208.0;
    private var _cy = 208.0;
    private var _k = 1.0;      // escala respecto a 416 px
    private var _dr = 163.9;   // radio de la esfera negra

    function initialize() {
        WatchFace.initialize();
    }

    function onLayout(dc as Dc) as Void {
        _bg = WatchUi.loadResource(Rez.Drawables.Background);
        _cx = dc.getWidth() / 2.0;
        _cy = dc.getHeight() / 2.0;
        _k = dc.getWidth() / 416.0;
        _dr = 163.9 * _k;
    }

    function onUpdate(dc as Dc) as Void {
        var clock = System.getClockTime();
        var burnIn = System.getDeviceSettings().requiresBurnInProtection;

        if (_sleep && burnIn) {
            drawAlwaysOn(dc, clock);
            return;
        }

        dc.drawBitmap(0, 0, _bg);
        drawDate(dc);
        drawHands(dc, clock, !_sleep);
    }

    function onEnterSleep() as Void {
        _sleep = true;
        WatchUi.requestUpdate();
    }

    function onExitSleep() as Void {
        _sleep = false;
        WatchUi.requestUpdate();
    }

    // ---------- Fecha en la ventana de las 3 ----------
    private function drawDate(dc as Dc) as Void {
        var info = Gregorian.info(Time.now(), Time.FORMAT_SHORT);
        var x = _cx + _dr * 0.76;
        dc.setColor(Graphics.COLOR_BLACK, Graphics.COLOR_TRANSPARENT);
        dc.drawText(x, _cy, Graphics.FONT_TINY, info.day.toString(),
            Graphics.TEXT_JUSTIFY_CENTER | Graphics.TEXT_JUSTIFY_VCENTER);
    }

    // ---------- Agujas ----------
    private function drawHands(dc as Dc, clock, showSeconds as Boolean) as Void {
        var ha = (clock.hour % 12) * 30.0 + clock.min * 0.5;
        var ma = clock.min * 6.0;
        var s = 416.0 * _k;

        // Horaria tipo "Mercedes"
        dc.setColor(ACERO, Graphics.COLOR_TRANSPARENT);
        bar(dc, ha, _dr * 0.38, s * 0.012, 0.0, 0.0, 0.0);
        var m = pt(_dr * 0.46, ha, 0.0, 0.0);
        dc.fillCircle(m[0], m[1], s * 0.048);
        dc.setColor(LUME, Graphics.COLOR_TRANSPARENT);
        dc.fillCircle(m[0], m[1], s * 0.040);
        dc.setColor(ACERO, Graphics.COLOR_TRANSPARENT);
        dc.setPenWidth(3);
        for (var i = 0; i < 3; i++) {
            var a = Math.toRadians(ha + i * 120 - 90);
            dc.drawLine(m[0], m[1], m[0] + s * 0.040 * Math.cos(a), m[1] + s * 0.040 * Math.sin(a));
        }
        dc.fillPolygon([pt(_dr * 0.52, ha + 3.5, 0.0, 0.0), pt(_dr * 0.52, ha - 3.5, 0.0, 0.0), pt(_dr * 0.60, ha, 0.0, 0.0)]);

        // Minutero tipo espada
        bar(dc, ma, _dr * 0.86, s * 0.013, 0.0, 0.0, 0.0);
        dc.setColor(LUME, Graphics.COLOR_TRANSPARENT);
        bar(dc, ma, _dr * 0.82, s * 0.008, 0.0, 0.0, 0.0);

        // Segundero con círculo luminoso
        if (showSeconds) {
            var sa = clock.sec * 6.0;
            dc.setColor(ACERO, Graphics.COLOR_TRANSPARENT);
            bar(dc, sa, _dr * 0.92, 1.5 * _k, _dr * 0.18, 0.0, 0.0);
            var c = pt(_dr * 0.66, sa, 0.0, 0.0);
            dc.fillCircle(c[0], c[1], s * 0.022);
            dc.setColor(LUME, Graphics.COLOR_TRANSPARENT);
            dc.fillCircle(c[0], c[1], s * 0.017);
        }

        dc.setColor(ACERO, Graphics.COLOR_TRANSPARENT);
        dc.fillCircle(_cx, _cy, s * 0.016);
    }

    // ---------- Pantalla siempre activa (AMOLED) ----------
    // Pocos píxeles encendidos y el dibujo se desplaza cada minuto
    // para cumplir la protección contra quemado de pantalla.
    private function drawAlwaysOn(dc as Dc, clock) as Void {
        dc.setColor(Graphics.COLOR_BLACK, Graphics.COLOR_BLACK);
        dc.clear();

        var shifts = [[4.0, 0.0], [0.0, 4.0], [-4.0, 0.0], [0.0, -4.0]];
        var sh = shifts[clock.min % 4];
        var ox = sh[0] * _k;
        var oy = sh[1] * _k;

        var ha = (clock.hour % 12) * 30.0 + clock.min * 0.5;
        var ma = clock.min * 6.0;

        dc.setColor(GRIS_AOD, Graphics.COLOR_TRANSPARENT);
        // marcas de 12, 3, 6 y 9
        for (var i = 0; i < 4; i++) {
            var p = pt(_dr * 0.85, i * 90.0, ox, oy);
            dc.fillCircle(p[0], p[1], 3 * _k);
        }
        // agujas finas que no tocan el centro
        barFrom(dc, ha, 18 * _k, _dr * 0.50, 2.0 * _k, ox, oy);
        barFrom(dc, ma, 18 * _k, _dr * 0.82, 1.5 * _k, ox, oy);
    }

    // ---------- Utilidades geométricas ----------
    private function pt(r as Float, angDeg as Float, ox as Float, oy as Float) as Array {
        var a = Math.toRadians(angDeg - 90);
        return [_cx + ox + r * Math.cos(a), _cy + oy + r * Math.sin(a)];
    }

    private function bar(dc as Dc, angDeg as Float, len as Float, halfW as Float, back as Float, ox as Float, oy as Float) as Void {
        barFrom(dc, angDeg, -back, len, halfW, ox, oy);
    }

    private function barFrom(dc as Dc, angDeg as Float, r1 as Float, r2 as Float, halfW as Float, ox as Float, oy as Float) as Void {
        var a = Math.toRadians(angDeg - 90);
        var cs = Math.cos(a);
        var sn = Math.sin(a);
        var nx = -sn * halfW;
        var ny = cs * halfW;
        var x1 = _cx + ox + r1 * cs;
        var y1 = _cy + oy + r1 * sn;
        var x2 = _cx + ox + r2 * cs;
        var y2 = _cy + oy + r2 * sn;
        dc.fillPolygon([[x1 + nx, y1 + ny], [x1 - nx, y1 - ny], [x2 - nx, y2 - ny], [x2 + nx, y2 + ny]]);
    }
}
