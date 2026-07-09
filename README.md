# Text Encryption & Decryption Tool

A simple desktop GUI application built with Python (Tkinter) that lets you encrypt
any text into a secure code, and decrypt that code back into the original text.

## Features
- Home page with two options: **Encryption Page** and **Decryption Page**
- **Encryption Page**: type text, click Encrypt — the encrypted code is
  automatically copied to your clipboard, a success popup appears, and the
  text box clears itself
- **Decryption Page**: paste an encrypted code, click Decrypt — the original
  text is shown, with a success popup
- Uses **Fernet** symmetric encryption (from the `cryptography` library),
  an industry-standard, secure encryption scheme

## Project Structure
```
text_encryption_project/
├── text_encryption_tool.py   # Main application file
├── requirements.txt          # Python dependencies
└── README.md                 # This file
```

## Setup & Run

1. Make sure Python 3 is installed on your system.
2. Install the required dependency:
   ```
   pip install -r requirements.txt
   ```
3. Run the application:
   ```
   python text_encryption_tool.py
   ```
4. A window will open on the **Home Page**. Choose either:
   - **Go to Encryption Page** — type text and click **Encrypt**. The
     encrypted code is copied to your clipboard automatically, a success
     popup appears, and the text box clears.
   - **Go to Decryption Page** — paste the encrypted code (Ctrl+V) and click
     **Decrypt**. The original text appears, with a success popup.
5. Use the **Back to Home** button on either page to return to the home page.

## How It Works
- The app uses the `cryptography` library's `Fernet` class, which combines
  AES encryption with authentication to keep data safe.
- A new encryption key is generated each time the app starts, so text
  encrypted in one session can only be decrypted in that same session.
  (This can be upgraded to save/load a key file so it persists across runs.)

## Possible Future Improvements
- Save the encryption key to a file so encrypted text can be decrypted later
- Add password-based encryption (so you type a password instead of using a random key)
- Add file encryption/decryption support
- Package as a standalone .exe using PyInstaller

## Tech Stack
- Python 3
- Tkinter (GUI)
- cryptography (Fernet encryption)
