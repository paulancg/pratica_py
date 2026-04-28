def inverterString(palavra):
    
    temp = ""
    for i in range( len(palavra)):
        temp = temp + palavra[len(palavra) - 1 - i]
    
    
    
    return temp

print(inverterString("tomeebom"))
print(inverterString("bombom"))
print(inverterString("obaobaoba"))
print(inverterString("haveacigar"))
