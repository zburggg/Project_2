from PyQt6.QtWidgets import *
from PyQt6.QtCore import *
from gui import *

class Logic(QMainWindow, Ui_MainWindow):
    def __init__(self) -> None:
        """
        Initializes the main window for the stopwatch. Setting up all the buttons, and displays, in their default
        states.
        """
        super().__init__()
        self.setupUi(self)
        self.timer = QTimer()
        self.timer.timeout.connect(self.update_display)
        # To understand the timeout and .start() of QTimer I had to Google AI Overview.
        # I wasn't able to get the timer started since I didn't understand the timeout function at first
        # Timeout method creates an actionable item at the user defined interval
        # Start method is somehow connected to timeout in QTimer
        # So it still uses the timeout every 1000 ms from the .start(1000) command
        # This is how update / display the time on the lcd_timer
        self.push_start.clicked.connect(self.start_timer)
        self.push_stop.clicked.connect(self.stop_timer)
        self.push_reset_timer.clicked.connect(self.reset_timer)
        self.push_lap.clicked.connect(self.record_lap)
        self.push_reset_laps.clicked.connect(self.reset_lap)
        self.lcd_timer.display("00:00")
        self.elapsed_seconds = 0
        self.current_lap = 0
        self.lap_lcd = [
            self.lcd_lap_1,
            self.lcd_lap_2,
            self.lcd_lap_3,
            self.lcd_lap_4,
            self.lcd_lap_5,
            self.lcd_lap_6,
            self.lcd_lap_7,
            self.lcd_lap_8,
            self.lcd_lap_9,
            self.lcd_lap_10 ]
        for lap_lcd in self.lap_lcd:
            lap_lcd.display("00:00")
        self.label_max_laps.setVisible(False)

    def start_timer(self) -> None:
        """
        Starts the stopwatch timer if it's not running.
        .start(1000) lets the timeout in the __init__ function know to perform
        an action every 1000 milliseconds (update the lcd_timer display in this case)
        """
        if self.timer.isActive() == False:
            self.timer.start(1000)
    def stop_timer(self) -> None:
        """
        Stops the stopwatch timer
        """
        self.timer.stop()
    def reset_timer(self) -> None:
        """
        Resets the stopwatch timer, elapsed seconds. If the timer is running it will also stop it before reset.
        """
        self.timer.stop()
        self.elapsed_seconds = 0
        self.lcd_timer.display("00:00")
    def update_display(self) -> None:
        """
        Since the timeout / start are in milliseconds, I created elapsed_seconds to help convert to minutes / seconds
        We then put it in a readable format and display it on the timer
        """
        self.elapsed_seconds += 1
        minutes = self.elapsed_seconds // 60
        seconds = self.elapsed_seconds % 60
        display_time = f"{minutes:02d}:{seconds:02d}"
        self.lcd_timer.display(display_time)
    def record_lap(self) -> None:
        """
        To record laps, I needed a way to step through each lcd_lap_#. I created a list, then used current_lap
        as the index enable to record the next lap. Once we reach lap 10, a warning message appears to let the user
        know to reset the laps if they wish to continue lapping their time.
        """
        if self.current_lap < 10:
            minutes = self.elapsed_seconds // 60
            seconds = self.elapsed_seconds % 60
            display_time = f"{minutes:02d}:{seconds:02d}"
            if display_time == "00:00":
                return
            self.lap_lcd[self.current_lap].display(display_time)
            self.current_lap += 1
        else:
            self.label_max_laps.setText("You've reached the max recordable laps. Reset Laps to continue recording.")
            self.label_max_laps.setVisible(True)


    def reset_lap(self):
        """
        Put warning text as invisible in case it came up and reset current laps. Then using the list, go into each
        index and return that display to 00:00
        """
        self.label_max_laps.setVisible(False)
        self.current_lap = 0
        for lap_lcd in self.lap_lcd:
            lap_lcd.display("00:00")

