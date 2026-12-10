text = input()
unique_char = set()

for symbol in text:
    unique_char.add(symbol)

unique_list = list(unique_char)

unique_list.sort()

for sym in unique_list:
    print(f"{sym}: {text.count(sym)} time/s")
