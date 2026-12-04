def ms_to_kmh(ms):
    return ms * 3.6

for speed in (10, 35):
    print(f'{speed} m/s = {ms_to_kmh(speed):g} km/h')
