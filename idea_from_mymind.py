def urname(name):
    unique_char = ""
    
    for i in name :
        if unique_char == "" or i != unique_char[-1]:
            unique_char += i
            
    print(unique_char)
        # print("".join(set(name)))
        # print(list(sorted(x)))
    
urname("mmoossttaaffaa")        