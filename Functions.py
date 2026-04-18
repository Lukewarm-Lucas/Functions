#Average
def avrg(lst):
    return sum(lst)/len(lst)
    
#Maximum
def maximum(lst):
    return max(lst)

#Minimum    
def minimum(lst):
    return min(lst)
    
#Middle
def middle(lst):
    if len(lst)%2 == 0:
        return  sorted(lst)[int(((len(lst))+1)/2)]
    else:
        return sorted(lst)[int(len(lst)/2)]
        
#Lenght
def lenght(lst):
    return len(lst)
    
#Sum
def sum_list(lst):
    return sum(lst)

#Sort
def sort(lst):
    return sorted(lst)

#Remove duplicates
def remove_dupl(list1):
    new_list = []
    for i in list1:
        if i not in new_list:
            new_list.append(i)
    return new_list

#Add a suffix to numbers
def suffix(n):
    n = str(n)
    nl = list(n)
    last = nl[-1]
    if last == "1":
        suffix = "st"
    elif last == "2":
        suffix = "nd"
    elif last == "3":
        suffix = "rd"
    else:
        suffix = "th"
    if nl[-2] == "1":
        suffix = "th"
    return (f"{n}{suffix}")

#Round down
def rounded_down(number):
    if round(number)<number:
        return round(number)
    else:
        return round(number)-1

#Round up      
def rounded_up(number):
    if round(number)>number:
        return round(number)
    else:
        return round(number)+1

#Round(up/down)
def rounded(number,updown):
    if updown.lower()=="down":
        if round(number)<number:
            return round(number)
        else:
            return round(number)-1
    elif updown.lower()=="up":
        if round(number)>number:
            return round(number)
        else:
            return round(number)+1

#Random list(lenght)
def generate(n):
    import random
    code = []
    for i in range(n):
        code.append(str(random.randint(0,9)))
    code = "".join(code)
    return code

#Reduce divisions
def reduce(num,denom):
    div = 0
    count = 0
    if num>=denom:
        div = num
    else:
        div = denom
    count = div
    for i in range(div):
        if num%count == 0 and denom%count == 0:
            num//=count
            denom//=count
        count-=1
    return num,denom

#Countdown/up
def count(way,start,end):
    count = 0
    final =[]
    start,end = int(start),int(end)
    if way.lower() == "down":
        if start>end:
            count = start
            while count>=end:
                final.append(count)
                count-=1
    if way.lower() == "up":
        if start<end:
            count = start
            while count<=end:
                final.append(count)
                count+=1
    return final

#Count letters (singular letter)
def add(letter,sentence):
    times = 0
    for i in sentence:
        if i == letter.lower():
            times += 1
    return times
    sentence = list(input("Sentence here: "))
    sentence = [x for x in sentence if x != " "]
    sentence = [i.lower() for i in sentence]
    sentence.sort()
    for i in set(sentence):
        return "There's", add(i,sentence),i,"in this sentence"

#Factorial  
def fact(n):
    n = int(n)
    n1=n
    for i in range(1,n):
        n1 *= n-i
    return n1

#Factorial addition
def fact_add(n):
    n = int(n)
    n1=n
    for i in range(1,n):
        n1 += n-i
    return n1

#Area of a triangle
def triangle(b,h):
    return (b*h)/2

#Area of a square   
def square(b,h):
    return b*h
    
#Area of a circle
def circle(r):
    pi = 3.14159265359
    return r*2*pi

#Area of a trapeze
def trapeze(B,b,h):
    return ((b+B)*h)/2

#Turn a list into a dictionnary
def dicti(list1):
    final={}
    for i in range(len(list1)):
        final[i+1]=list1[i]
    return final

#Count with a conditon of divisibility
def cond_count(n,cond):
    final=[]
    count = 1
    for i in range(1,n+1):
        if i%cond == 0:
            final.append(i)
        i+=1
    return final

#Replace something in a list
def replace(lst,og,change):
    if og in lst:
        place = lst.index(og)
    lst[place]=change
    return lst