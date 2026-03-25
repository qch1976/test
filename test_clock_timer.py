import unittest
from unittest.mock import patch

import clock_timer


class DummyRoot:
    def __init__(self):
        self.title_text = None
        self.after_calls = []

    def title(self, text):
        self.title_text = text

    def after(self, ms, callback):
        self.after_calls.append((ms, callback))


class DummyWidget:
    def __init__(self, *args, **kwargs):
        self.text = ""

    def config(self, **kwargs):
        if "text" in kwargs:
            self.text = kwargs["text"]

    def pack(self, *args, **kwargs):
        pass

    def grid(self, *args, **kwargs):
        pass


class DummyEntry:
    def __init__(self, *args, **kwargs):
        self._value = ""

    def get(self):
        return self._value

    def grid(self, *args, **kwargs):
        pass


class TestClockTimerApp(unittest.TestCase):
    def setUp(self):
        # Patch tk widgets to avoid real GUI dependency
        self.patcher_label = patch("clock_timer.tk.Label", DummyWidget)
        self.patcher_frame = patch("clock_timer.tk.Frame", DummyWidget)
        self.patcher_entry = patch("clock_timer.tk.Entry", DummyEntry)
        self.patcher_button = patch("clock_timer.tk.Button", DummyWidget)

        self.patcher_label.start()
        self.patcher_frame.start()
        self.patcher_entry.start()
        self.patcher_button.start()

    def tearDown(self):
        self.patcher_label.stop()
        self.patcher_frame.stop()
        self.patcher_entry.stop()
        self.patcher_button.stop()

    def test_start_countdown_valid_starts_thread(self):
        app = clock_timer.ClockTimerApp(DummyRoot())
        app.minutes_entry._value = "1"

        with patch.object(clock_timer.ClockTimerApp, "run_countdown") as mocked_run:
            app.start_countdown()

            mocked_run.assert_called_once_with(60)
            self.assertTrue(app.running)
            self.assertIsNotNone(app.timer_thread)
            app.timer_thread.join(timeout=1)
            self.assertFalse(app.timer_thread.is_alive())

    def test_start_countdown_already_running_shows_warning(self):
        app = clock_timer.ClockTimerApp(DummyRoot())
        app.running = True
        app.minutes_entry._value = "1"

        with patch("clock_timer.messagebox.showwarning") as mock_warn:
            app.start_countdown()
            mock_warn.assert_called_once()

    def test_start_countdown_invalid_input_shows_error(self):
        app = clock_timer.ClockTimerApp(DummyRoot())
        app.minutes_entry._value = "abc"

        with patch("clock_timer.messagebox.showerror") as mock_err:
            app.start_countdown()
            mock_err.assert_called_once()
            self.assertFalse(app.running)


if __name__ == "__main__":
    unittest.main()
