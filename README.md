# Caesar Cipher CLI Tool

A lightweight, Python-based Command Line Interface (CLI) tool for encrypting and decrypting text using the **Caesar Cipher** algorithm.

## 🚀 Overview

The Caesar Cipher is one of the simplest and most widely known encryption techniques. It is a type of substitution cipher in which each letter in the plaintext is replaced by a letter some fixed number of positions down the alphabet.

This tool handles:

  * **Uppercase and Lowercase** letters while maintaining their case.
  * **Non-alphabetic characters** (spaces, punctuation, numbers) remain unchanged.
  * **Shift normalization**, allowing for shifts greater than 26 or negative integers.

-----

## 🛠️ Installation

1.  **Clone the repository:**

    ```bash
    git clone https://github.com/your-username/caesar-cipher.git
    cd caesar-cipher
    ```

2.  **Ensure you have Python installed:**
    This script requires Python 3.x. No external dependencies are needed.

-----

## 💻 Usage

The tool is executed via the terminal using `argparse` flags.

### Command Structure

```bash
python caesar.py --mode [encrypt|decrypt] --text "Your message" --shift [integer]
```

### Examples

**Encryption:**

```bash
python caesar.py --mode encrypt --text "Hello, World!" --shift 3
# Result: Khoor, Zruog!
```

**Decryption:**

```bash
python caesar.py --mode decrypt --text "Khoor, Zruog!" --shift 3
# Result: Hello, World!
```

-----

## 🧮 How it Works

The cipher uses modular arithmetic to shift characters within the bounds of the 26-letter alphabet.

For an encryption shift $n$ and a character $x$ (where A = 0, B = 1, ...), the transformation is defined as:

$$E_n(x) = (x + n) \pmod{26}$$

The decryption is simply the inverse:

$$D_n(x) = (x - n) \pmod{26}$$

-----

## 📝 Code Features

  * **OOP Design**: Uses a `CaesarCipher` class for easy integration into other projects.
  * **Input Validation**: Automatically handles shift values larger than the alphabet using `shift % 26`.
  * **Preservation**: Non-alpha characters like `!`, `@`, or `     ` are passed through the transformation without modification.

## 📄 License

This project is open-source and available under the [MIT License](https://www.google.com/search?q=LICENSE).
