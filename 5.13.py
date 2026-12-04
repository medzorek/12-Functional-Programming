import matplotlib.pyplot as plt

medals = [{'country': 'Denmark', 'gold': 2, 'silver': 4, 'bronze': 6},
          {'country': 'Finland', 'gold': 5, 'silver': 0, 'bronze': 4},
          {'country': 'USA', 'gold': 12, 'silver': 5, 'bronze': 11},
          {'country': 'Peru', 'gold': 0, 'silver': 1, 'bronze': 7}]
countries = list(map(lambda m: m['country'], medals))
totals = list(map(lambda m: m['gold'] + m['silver'] + m['bronze'], medals))
plt.bar(countries, totals)
plt.title('Total medals won by country')
plt.xlabel('Country')
plt.ylabel('Number of medals')
plt.tight_layout()
plt.show()
