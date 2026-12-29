decibel = int(input())

if decibel < 30:
    print("quieter than quiet room")
elif decibel == 30:
    print("quiet room")
elif decibel < 70:
    print("between quiet room and alarm clock")
elif decibel == 70:
    print("alarm clock")
elif decibel < 100:
    print("between alarm clock and crying baby")
elif decibel == 100:
    print("crying baby")
elif decibel < 140:
    print("between crying baby and jet engine")
elif decibel == 140:
    print("jet engine")
else:
    print("louder than jet engine")
