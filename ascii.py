def shift_and_crack(target):
    for shift in range(256):
        candidate = ''.join(chr((ord(char) + shift) % 256) for char in target)
        print(f'尝试位移：{shift}，当前字符串：{candidate}')
    return None

target_string = "ek`fz40010|"

result = shift_and_crack(target_string)

