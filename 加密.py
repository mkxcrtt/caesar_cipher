def encrypt(text, shift):
    result = []
    for ch in text:
        if ch.isalpha():
            base = ord('A') if ch.isupper() else ord('a')
            result.append(chr((ord(ch) - base + shift) % 26 + base))
        else:
            result.append(ch)
    return ''.join(result)

if __name__ == "__main__":
    plain = input("请输入明文: ")
    shift = int(input("请输入移位值: "))
    cipher = encrypt(plain, shift)
    print(f"加密结果: {cipher}")