import zlib
import binascii
with open('5B.zlib', 'rb') as f:
    compressed_data = f.read()

try:
    compressed_data = zlib.decompress(compressed_data)
except zlib.error as e:
    print("解压失败:", e)

print(compressed_data)