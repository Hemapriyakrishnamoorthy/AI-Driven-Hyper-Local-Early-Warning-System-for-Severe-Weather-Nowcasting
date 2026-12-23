import datetime

print("=" * 60)
print(" AI-DRIVEN HYPER-LOCAL EARLY WARNING SYSTEM ")
print("       FOR SEVERE WEATHER NOWCASTING")
print("=" * 60)

# Weather data collection
def get_weather_data():

    print("\nEnter Current Weather Details")

    location = input("Enter Location: ")

    temperature = float(input("Enter Temperature (C): "))
    humidity = float(input("Enter Humidity (%): "))
    wind_speed = float(input("Enter Wind Speed (km/h): "))
    rainfall = float(input("Enter Rainfall (mm): "))
    pressure = float(input("Enter Atmospheric Pressure (hPa): "))

    return location, temperature, humidity, wind_speed, rainfall, pressure


# Weather risk analysis
def analyze_weather(temp, humidity, wind, rain, pressure):

    risk_score = 0
    warnings = []

    if temp >= 40:
        risk_score += 25
        warnings.append("Extreme Heat Warning")

    elif temp >= 35:
        risk_score += 15
        warnings.append("High Temperature")

    if humidity >= 85:
        risk_score += 15
        warnings.append("Very High Humidity")

    if wind >= 60:
        risk_score += 25
        warnings.append("Strong Wind Warning")

    elif wind >= 40:
        risk_score += 15
        warnings.append("High Wind Speed")

    if rain >= 50:
        risk_score += 25
        warnings.append("Heavy Rainfall Warning")

    elif rain >= 20:
        risk_score += 15
        warnings.append("Moderate Rainfall")

    if pressure < 990:
        risk_score += 20
        warnings.append("Low Atmospheric Pressure")

    return min(risk_score, 100), warnings


# Risk level classification
def classify_risk(score):

    if score >= 60:
        return "HIGH RISK"

    elif score >= 30:
        return "MEDIUM RISK"

    else:
        return "LOW RISK"


# Safety recommendations
def safety_recommendations(level):

    print("\nSAFETY RECOMMENDATIONS")

    if level == "HIGH RISK":
        print("- Stay indoors and avoid unnecessary travel.")
        print("- Follow official weather department alerts.")
        print("- Keep emergency supplies ready.")
        print("- Avoid flooded roads and open areas.")

    elif level == "MEDIUM RISK":
        print("- Monitor weather updates regularly.")
        print("- Carry necessary safety equipment.")
        print("- Avoid exposed outdoor locations.")

    else:
        print("- Weather conditions appear relatively stable.")
        print("- Continue monitoring weather information.")


# Display weather report
def display_report(location, temp, humidity,
                   wind, rain, pressure, score, warnings):

    level = classify_risk(score)

    print("\n" + "=" * 60)
    print("             WEATHER MONITORING REPORT")
    print("=" * 60)

    print("Date and Time:", datetime.datetime.now())
    print("Location:", location)
    print("Temperature:", temp, "C")
    print("Humidity:", humidity, "%")
    print("Wind Speed:", wind, "km/h")
    print("Rainfall:", rain, "mm")
    print("Atmospheric Pressure:", pressure, "hPa")

    print("\nWeather Risk Score:", score, "/100")
    print("Risk Classification:", level)

    print("\nWEATHER WARNINGS")

    if warnings:
        for warning in warnings:
            print("*", warning)
    else:
        print("No major warning detected.")

    safety_recommendations(level)

    print("\n" + "=" * 60)
    print("             END OF WEATHER REPORT")
    print("=" * 60)


# Main application
def main():

    while True:

        print("\nMAIN MENU")
        print("1. Monitor Weather")
        print("2. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":

            try:
                data = get_weather_data()

                location, temp, humidity, wind, rain, pressure = data

                if not (0 <= humidity <= 100):
                    print("Invalid humidity value.")
                    continue

                if min(wind, rain) < 0 or pressure <= 0:
                    print("Invalid weather values.")
                    continue

                score, warnings = analyze_weather(
                    temp, humidity, wind, rain, pressure
                )

                display_report(
                    location, temp, humidity,
                    wind, rain, pressure, score, warnings
                )

            except ValueError:
                print("Please enter valid numerical values.")

        elif choice == "2":
            print("Thank you for using the Weather Monitoring System!")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
