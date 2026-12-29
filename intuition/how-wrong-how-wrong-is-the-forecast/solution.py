import numpy
def wrongness(forecast, actual):
    # forecast, actual: temperatures, one per day
    # return how wrong the forecast was (0 = perfect)
    return sum([abs(a - f) ** 2 for f, a in zip(forecast, actual)]) / len(forecast)
        
