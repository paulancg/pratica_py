def ehPalindromo(palavra):
    
    flag = True
    
    #if len(palavra) % 2 == 0:
    for a in range(len(palavra)//2):
        if palavra[a] != palavra[len(palavra) - 1 - a]:
            flag = False
    
        
    
    
    return flag


print(ehPalindromo("adad"))
print (ehPalindromo("daccad"))
print(ehPalindromo("ababbaba"))
print(ehPalindromo("abababaaab"))

print(ehPalindromo("adaad"))
print (ehPalindromo("dacicad"))
print(ehPalindromo("ababjjjbaba"))
print(ehPalindromo("abababaab"))
