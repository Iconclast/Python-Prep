import Toybox.Application;
import Toybox.Lang;
import Toybox.WatchUi;

class StarbucksApp extends Application.AppBase {

    function initialize() {
        AppBase.initialize();
    }

    function getInitialView() {
        return [new StarbucksView()];
    }
}
