medals = [{'country': 'Denmark', 'gold': 2, 'silver': 4, 'bronze': 6},
          {'country': 'Finland', 'gold': 5, 'silver': 0, 'bronze': 4},
          {'country': 'USA', 'gold': 12, 'silver': 5, 'bronze': 11},
          {'country': 'Peru', 'gold': 0, 'silver': 1, 'bronze': 7}]
result = list(filter(lambda m: m['gold'] + m['silver'] + m['bronze'] >= 10, medals))
print('COUNTRIES WITH AT LEAST 10 MEDALS')
for m in result:
    print(f"{m['country']}: {m['gold']},{m['silver']},{m['bronze']}")
