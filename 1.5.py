def avg_speed(distance, hours, minutes):
    return distance / (hours + minutes / 60)

distance = float(input('Enter distance in km: '))
hours = int(input('Enter number of travel hours: '))
minutes = int(input('Enter number of travel minutes: '))
if hours + minutes / 60 > 0:
    print(f'Average speed: {avg_speed(distance, hours, minutes):.1f} km/h')
else:
    print('Travel time must be positive.')
