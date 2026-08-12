with open("raw_sales.csv", "r", encoding="utf-8") as f:
    line = f.readline()
for ch in line[:30]:
    print(repr(ch), hex(ord(ch)))