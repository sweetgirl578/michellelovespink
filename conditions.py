def check_temperature(temp):
    if temp < 0:
        return "freezing"
    elif temp >15:
        return "cold"
    elif temp >25:
        return "mild"
    elif temp <25:
        return "hot"