import argparse

class CaesarCipher:
    def __init__(self, shift):
        # Normalize shift to be within 0-25
        self.shift = shift % 26

    def transform(self, text, mode='encrypt'):
        result = ""
        # For decryption, we simply reverse the shift
        current_shift = self.shift if mode == 'encrypt' else -self.shift
        
        for char in text:
            if char.isupper():
                # Apply shift and wrap around using ASCII 65 ('A')
                result += chr((ord(char) - 65 + current_shift) % 26 + 65)
            elif char.islower():
                # Apply shift and wrap around using ASCII 97 ('a')
                result += chr((ord(char) - 97 + current_shift) % 26 + 97)
            else:
                # Keep punctuation and spaces as is
                result += char
        return result

def main():
    parser = argparse.ArgumentParser(description="General Caesar Cipher Tool")
    parser.add_argument("--mode", choices=['encrypt', 'decrypt'], required=True)
    parser.add_argument("--text", type=str, required=True)
    parser.add_argument("--shift", type=int, required=True)

    args = parser.parse_args()
    cipher = CaesarCipher(args.shift)
    
    output = cipher.transform(args.text, args.mode)
    print(f"\nResult: {output}\n")

if __name__ == "__main__":
    main()