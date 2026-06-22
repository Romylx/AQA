class Temperature:
    def __init__(self, celsius):
        self._celsius = celsius
    @property
    def celsius(self):
        return self._celsius

    @property
    def fahrenheit(self):
        return  self._celsius * 9 / 5 + 32

temp = Temperature(25)
print(temp.celsius)      # 25
print(temp.fahrenheit)



class CurrencyConverter:
    def __init__(self, rubles):
        self._rubles = rubles
    
    @property
    def rubles(self):
        return self._rubles
    
    @rubles.setter
    def rubles(self, value):
        if value < 0:
            raise ValueError("Сумма отрицательная")
        else:
            self._rubles = value
    @property
    def dollars(self):
        return self._rubles/90
    
    @property
    def euros(self):
        return self._rubles/98



class TimeCalculator:
    def __init__(self, seconds):
        self._seconds = seconds

    @property
    def seconds(self):
        return self._seconds
    
    @seconds.setter
    def seconds(self, seconds):
        if seconds < 0:
            raise ValueError("Время не может быть отрицательным")
        else:
            self._seconds = seconds
    
    @property
    def minutes(self):
        return self._seconds/60

    @property
    def hours(self):
        return self._seconds/3600
    
    @property
    def time_str(self):
        h = self._seconds // 3600
        m = (self._seconds % 3600) // 60
        s = self.seconds % 60
        return f"{h:02d}:{m:02d}:{s:02d}"



