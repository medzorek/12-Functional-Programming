def incorrect_fill(capacity, tolerance):
    return lambda volume: abs(volume - capacity) > capacity * tolerance / 100

capacity = 500
tolerance = 2
bottles = [508, 500, 512, 499, 492, 511, 503, 476, 501, 509]
incorrect = list(filter(incorrect_fill(capacity, tolerance), bottles))
percentage = len(incorrect) / len(bottles) * 100
print(f'Bottle capacity:    {capacity}ml')
print(f'Filling tolerance:  {tolerance}%')
print('Filled bottles:    ', ','.join(map(str, bottles)))
print(f'Incorrectly filled: {percentage:g}%')
