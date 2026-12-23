

class WeatherPrediction:

    def __init__(self, temperature, humidity,
                 wind_speed, rainfall, pressure):

        self.temperature = temperature
        self.humidity = humidity
        self.wind_speed = wind_speed
        self.rainfall = rainfall
        self.pressure = pressure

        self.risk_score = 0
        self.warnings = []


    
    def check_temperature(self):

        if self.temperature >= 40:
            self.risk_score += 25
            self.warnings.append("Extreme Heat Warning")

        elif self.temperature >= 35:
            self.risk_score += 15
            self.warnings.append("High Temperature")


    
    def check_humidity(self):

        if self.humidity >= 85:
            self.risk_score += 15
            self.warnings.append("High Humidity")


    
    def check_wind(self):

        if self.wind_speed >= 60:
            self.risk_score += 25
            self.warnings.append("Strong Wind Warning")

        elif self.wind_speed >= 40:
            self.risk_score += 15
            self.warnings.append("High Wind Speed")



    def check_rainfall(self):

        if self.rainfall >= 50:
            self.risk_score += 25
            self.warnings.append("Heavy Rainfall Warning")

        elif self.rainfall >= 20:
            self.risk_score += 15
            self.warnings.append("Moderate Rainfall")


    
    def check_pressure(self):

        if self.pressure < 990:
            self.risk_score += 20
            self.warnings.append("Low Atmospheric Pressure")


    
    def predict_weather(self):

        self.check_temperature()
        self.check_humidity()
        self.check_wind()
        self.check_rainfall()
        self.check_pressure()

        self.risk_score = min(self.risk_score, 100)

        if self.risk_score >= 60:
            level = "HIGH RISK"

        elif self.risk_score >= 30:
            level = "MEDIUM RISK"

        else:
            level = "LOW RISK"

        return self.risk_score, level, self.warnings


if __name__ == "__main__":

    print("WEATHER RISK PREDICTION")

    temp = float(input("Enter Temperature: "))
    humidity = float(input("Enter Humidity: "))
    wind = float(input("Enter Wind Speed: "))
    rain = float(input("Enter Rainfall: "))
    pressure = float(input("Enter Pressure: "))

    model = WeatherPrediction(
        temp, humidity, wind, rain, pressure
    )

    score, level, warnings = model.predict_weather()

    print("\nWeather Risk Score:", score)
    print("Risk Level:", level)

    print("\nWeather Warnings:")

    for warning in warnings:
        print("-", warning)
