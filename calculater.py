a=int(input("enter a="))
c=input("enter oprent=")
b=int(input("enter b="))
if(c=="+"):
    print("addition of ",a,"&",b,"will be:",a+b)
elif(c=="-"):
    print(a,"-",b,"will be:",a-b)
elif(c=="*"):
    print("multiplication of ",a,"&",b,"will be:",a*b)
elif(c=="/"):
    print("divisaion of ",a,"&",b,"will be:",a/b)
elif(c=="//"):
    print("intiger divisaion of ",a,"&",b,"will be:",a//b)
else:
    print("enter correct oprent")