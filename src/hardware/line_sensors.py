from machine import Pin

class LineSensors:
    def __init__(self, left_pin=3, right_pin=2):
        self.sensor_left = Pin(left_pin, Pin.IN)
        self.sensor_right = Pin(right_pin, Pin.IN)
    def read_left_line(self):
        return self.sensor_left.value()
    def read_right_line(self):
        return self.sensor_right.value()

