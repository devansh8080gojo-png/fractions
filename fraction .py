print("Enter a number (numerator)")
numn=int(input())
print ("Enter a number (denomenater)")
numd=int(input())

if numn%numd==0:
    print(numn,"is divisable by", numd)
else:
    print(numn,"is not divisable by", numd)
