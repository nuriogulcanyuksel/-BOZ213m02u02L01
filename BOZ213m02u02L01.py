digits = [ '1111110',  
           '0110000',  
           '1101101',  
           '1111001',  
           '0110011',  
           '1011011',  
           '1011111',  
           '1110000',  
           '1111111',  
           '1111011',  
         ]

def led(yaniyor):
    return '#' if yaniyor else ' '

def print_number(num):
    satirlar = ['', '', '', '', '']          
    for rakam in str(num):                    
        kod = digits[int(rakam)]
        a, b, c, d, e, f, g = [x == '1' for x in kod]
        parcalar = [
            led(a or f) + led(a) + led(a or b),           
            led(f)      + ' '    + led(b),                
            led(f or e or g) + led(g) + led(b or c or g), 
            led(e)      + ' '    + led(c),                
            led(d or e) + led(d) + led(d or c),           
        ]
        for i in range(5):
            satirlar[i] += parcalar[i] + ' '
    for s in satirlar:
        print(s)

print_number(int(input("Enter the number you wish to display: ")))
