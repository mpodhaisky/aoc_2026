S = input().split(" ")

def press(cur, button):
    if button[1]=="*":
        return cur * int(button[2:-1])
    if button[2]=="-":
        return int(str(cur).replace(button[1],button[-2]))
    if button[1].isdigit():
        return int(str(cur)+button[1])
    if button[1] == "/":
        return cur // int(button[2:-1])
    if button[1] =="o":
        return int(oct(cur)[2:])
    return int("0"+(str(cur))[:-1])


seen = {0} 
for i in range(len(S)):
    A = press(0,S[i])
    seen.add(A)
    for j in range(len(S)):
        B = press(A,S[j])
        seen.add(B)
        for k in range(len(S)):
            C = press(B,S[k])
            seen.add(C)
            
print(sum(seen))
