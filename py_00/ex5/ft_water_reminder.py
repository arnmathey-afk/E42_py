def ft_water_reminder():
    days = 4
    print(f"Days since last watering: {days}")
    if int(days) > 2:
        print("Water the plants!")
    else:
        print("Plants are fine")
