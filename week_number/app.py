import datetime
import os
import sys
import rumps


class WeekNumberApp(rumps.App):
    def __init__(self):
        super().__init__("W??", quit_button="Quit")
        self._last_updated = rumps.MenuItem("Last updated: —")
        self._last_updated.set_callback(None)
        self.menu = [self._last_updated, rumps.MenuItem("Restart", callback=self._restart)]
        self._timer = rumps.Timer(self._refresh, 3600)
        self._timer.start()
        self._refresh(None)

    def _refresh(self, _):
        try:
            week = datetime.date.today().isocalendar()[1]
            self.title = f"W{week}"
            self._last_updated.title = f"Last updated: {datetime.datetime.now().strftime('%H:%M')}"
        except Exception:
            self.title = "W??"

    def _restart(self, _):
        os.execv(sys.executable, [sys.executable] + sys.argv)


def main():
    WeekNumberApp().run()


if __name__ == "__main__":
    main()
