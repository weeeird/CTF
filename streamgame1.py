def lfsr(R,mask):
    output = (R << 1) & 0xffffff
    i=(R&mask)&0xffffff
    lastbit=0
    while i!=0:
        lastbit^=(i&1)
        i=i>>1
    output^=lastbit
    return (output,lastbit)

mask    =   0b1010011000100011100
key=[85,56,247,66,193,13,178,199,237,224,36,58]

for R in range(2**19):
    k=R
    judge=0
    for i in range(12):
        tmp=0
        for j in range(8):
            (R,out)=lfsr(R,mask)
            tmp=(tmp<<1)^out
        if tmp!=key[i]:
            judge=1
            break
    if judge==0:
        print(bin(k))
        break
        
