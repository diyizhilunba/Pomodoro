from PyQt6.QtCore import Qt, QObject, QTime, QTimer, pyqtSignal
import sys

class PomodoroModel(QObject):
    # --- SIGNALS ---
    # The Model broadcasts these messages. 
    # The View/Controller will listen to them.
    # 'str' means this signal carries a string (the formatted time "25:00")
    time_updated = pyqtSignal(str) # a signal that outputs a string that should be sent when time updated
    
    # This signal carries no data, just means "We are done"
    timer_finished = pyqtSignal() # a signal should be sent when timer finished
    
    mode_changed = pyqtSignal(str) # use string here so that view can directly use and modify no logic
    
    def __init__(self):
        # qt setup
        super().__init__()
        
        # data
        self.work_minutes, self.rest_minutes = 25, 5
        self.is_break = False
        self.total_seconds = 0
        
        # Use QTimer to track time
        self.timer = QTimer()
        self.timer.setInterval(1000)
        # connect timer with the function that show update every heart beat
        self.timer.timeout.connect(self._tick) 
        self.load_timer()
        
        
        
    def start(self):
        self.timer.start()
    
    def stop(self):
        self.timer.stop()
        
    
    def reset(self):
        self.stop()
        self.is_break = False
        self.load_timer()
    
    
    def _tick(self):
        self.total_seconds -= 1
        if(self.total_seconds < 0):
            self._handle_timer_end()
        else:
            time_str = self._format_time(self.total_seconds)
            self.time_updated.emit(time_str)
    
    def _handle_timer_end(self):
        '''
        handle what happens when timer hits 0:
        stop the timer
        flip to the other state, reload timer, wait for the start
        notify ui about the mode change
        :param self: Description
        :return: Description
        :rtype: Any
        '''
        self.stop()
        self.timer_finished.emit()
        
        self.is_break = not self.is_break
        mode_name = 'Break' if self.is_break else 'Work'
        self.mode_changed.emit(mode_name)
        
        self.load_timer()
        
            
    
    def _format_time(self, total_seconds):
        '''
        return the current time in minute:second format
        
        :param self: Description
        :param total_seconds: int total seconds left
        '''
        minute, second = total_seconds // 60, total_seconds % 60
        return f"{minute: 02} : {second: 02}"
                
    def load_timer(self):
        '''
        Loads the minutes into seconds based on state
        
        :param self: Description
        '''
        if not self.is_break:
            self.total_seconds = self.work_minutes * 60
        else:
            self.total_seconds = self.rest_minutes * 60
        self.time_updated.emit(self._format_time(self.total_seconds))
        
    
        
        
        
    