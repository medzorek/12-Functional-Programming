import matplotlib.pyplot as plt

temperatures = {'Krakow': 7, 'Warszawa': -2, 'Sopot': 4, 'Koszalin': -1, 'Opole': 3}
cities = list(map(lambda item: item[0], temperatures.items()))
values = list(map(lambda item: item[1], temperatures.items()))
plt.bar(cities, values)
plt.title('Temperatures recorded in cities')
plt.xlabel('City')
plt.ylabel('Temperature (°C)')
plt.tight_layout()
plt.show()
