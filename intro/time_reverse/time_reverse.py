t = int(input())
d = t // 86400
h = (t % 86400) // 3600
m = (t % 3600) // 60
s = t % 60
print(d, h, m, s)
