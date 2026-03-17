fh,sh,summ,i,avg1=0,0,0,0,0
ls=10000
stop=True

while(stop):
    i=i+1
    
    if(i==5):
        stop=False
    
    score=int(input("Enter the Score :"))
    summ=summ+score

    if(fh<score):
        sh=fh
        fh=score
        
    else:
        pass
    
    if(fh>score):
        if(sh<score):
            sh=score

    if(ls>score):
        ls=score
        
avg1=summ/i
print(avg1)
print(fh)
print(sh)
print(ls)
