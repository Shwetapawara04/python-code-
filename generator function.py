import datetime as d 
day = 0 
today = d.date(2026,11,19)
def gen_next_date(): 
    global day 
    while True:     
        day += 1    
        yield d.date(2026,11,19+day)  
print(today) 
gen = gen_next_date()
for i in range(7):  
    print(next(gen))
