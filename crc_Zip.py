# coding:utf-8
import zipfile
import string
import binascii

real_crc = 0x359D50F8
for y in range(100000, 999999):
    if real_crc == (binascii.crc32(str(y).encode()) & 0xffffffff):
        print(y)
        break





