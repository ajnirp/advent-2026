import collections

with open('1.txt', 'r') as file:
    freq = list(collections.Counter(file.readlines()).items())
    freq.sort(key=lambda pair: pair[1], reverse=True)

product = 1
for i in range(3):
    product *= int(freq[i][0])

print(product)  # 485695285

product = 1
for i in range(3):
    product *= int(freq[-(i+1)][0])

print(product)  # 104035328
