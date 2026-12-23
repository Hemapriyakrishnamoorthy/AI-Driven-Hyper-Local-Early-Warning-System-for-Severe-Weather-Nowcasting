import datetime


def collect_weather_data():

    print("\n===== WEATHER DATA COLLECTION =====")

    weather = {}

    weather["location"] = input("Enter Location: ")

    weather["temperature"] = float(
        input("Enter Temperature (C): ")
    )

    weather["humidity"] = float(
        input("Enter Humidity (%): ")
    )

    weather["wind_speed"] = float(
        input("Enter Wind Speed (km/h): ")
    )

    weather["rainfall"] = float(
        input("Enter Rainfall (mm): ")
    )

    weather["pressure"] = float(
        input("Enter Atmospheric Pressure (hPa): ")
    )

    weather["date"] = datetime.datetime.now()

    return weather

def validate_weather_data(weather):

    if not 0 <= weather["humidity"] <= 100:
        return False

    if weather["temperature"] < -90:
        return False

    if weather["wind_speed"] < 0:
        return False

    if weather["rainfall"] < 0:
        return False

    if weather["pressure"] <= 0:
        return False

    return True




def display_weather_data(weather):

    print("\n===== WEATHER DETAILS =====")

    print("Location:", weather["location"])
    print("Temperature:", weather["temperature"], "C")
    print("Humidity:", weather["humidity"], "%")
    print("Wind Speed:", weather["wind_speed"], "km/h")
    print("Rainfall:", weather["rainfall"], "mm")
    print("Pressure:", weather["pressure"], "hPa")
    print("Date:", weather["date"])




if __name__ == "__main__":

    data = collect_weather_data()

    if validate_weather_data(data):

        print("\nWeather data collected successfully!")
        display_weather_data(data)

    else:

        print("\nInvalid weather data!")
