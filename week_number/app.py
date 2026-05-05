import datetime
import rumps


class WeekNumberApp(rumps.App):
    def __init__(self):
        week = datetime.date.today().isocalendar()[1]
        super().__init__(f"W{week}", quit_button="Quit")
        self._timer = rumps.Timer(self._refresh, 3600)
        self._timer.start()

    def _refresh(self, _):
        self.title = f"W{datetime.date.today().isocalendar()[1]}"


def main():
    WeekNumberApp().run()


if __name__ == "__main__":
    main()
