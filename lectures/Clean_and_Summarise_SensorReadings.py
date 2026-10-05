#A valid reading must be between 0 and 50 inclusive. Create a list containing only valid readings.
#Use continue to skip missing or invalid values. Then display the clean list, its average and
#every valid reading above 30 as an alert.

readings = [21.5, None, 24.0, 31.2, -4.0, 28.5, None, 35.1]
clean_readings = []
alerts = []

for reading in readings:
    if reading is None:
        continue
    if not (0 <= reading <= 50):
        continue
    clean_readings.append(reading)
    if reading > 30:
        alerts.append(reading)

print("Clean readings:", clean_readings)
print("Average:", sum(clean_readings) / len(clean_readings) if clean_readings else 0)
print("Alerts:", alerts)