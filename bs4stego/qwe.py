# @Time    : 2022/3/18 14:36
# @Author  : 南黎
# @FileName: QWE密码.py

#qwe密码解密，输入字符串，返回解密的明文
def encrypt_qwe(s):
    DIC_QWE = "a2b3c4d5e6f7gjkilhmnorspqtuvwyxz"
    DIC_ABC = "abcdefghijklmnopqrstuvwxyz234567"
    result=""
    for i in s:
        for j in range(len(DIC_ABC)):
            if i==DIC_QWE[j]:
                result=result+DIC_ABC[j]
    return result

s="GJODMYN4IJFDLG7N7WQPDPTPJATRXR3MKRBRXTMGGCVBBE62IO"
s=s.lower()#统一转化为小写
s=s.strip().replace(" ","")#去掉空格

print(encrypt_qwe(s).upper())

