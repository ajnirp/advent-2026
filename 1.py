from collections import defaultdict

with open('1.txt', 'r') as file:
    lines = file.readlines()

freq = defaultdict(int)
for line in lines:
    val = int(line.strip())
    freq[val] += 1

freq_list = list(freq.items())
freq_list.sort(key=lambda pair: pair[1], reverse=True)

product = 1
for i in range(3):
    product *= freq_list[i][0]

print(product)  # 485695285

product = 1
for i in range(3):
    product *= freq_list[-(i+1)][0]

print(product)  # 104035328
