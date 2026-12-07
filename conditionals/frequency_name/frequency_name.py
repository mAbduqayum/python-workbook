frequency = int(input())

if frequency < 3 * 10**9:
    print("radio waves")
elif frequency < 3 * 10**12:
    print("microwaves")
elif frequency < 4.3 * 10**14:
    print("infrared light")
elif frequency < 7.5 * 10**14:
    print("visible light")
elif frequency < 3 * 10**17:
    print("ultraviolet light")
elif frequency < 3 * 10**19:
    print("X-rays")
else:
    print("gamma rays")
