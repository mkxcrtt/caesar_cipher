def decrypt(text, shift):
    result = []
    for ch in text:
        if ch.isalpha():
            base = ord('A') if ch.isupper() else ord('a')
            result.append(chr((ord(ch) - base - shift) % 26 + base))
        else:
            result.append(ch)
    return ''.join(result)

if __name__ == "__main__":
    cipher = input("请输入密文: ")
    shift = int(input("请输入移位值: "))
    plain = decrypt(cipher, shift)
    print(f"解密结果: {plain}")