# 📄 PDF Digital Signature Tool using DSA

## 📌 Project Overview

This project is a Python-based implementation of a **Digital Signature System** for PDF documents using the **Digital Signature Algorithm (DSA)**.

The tool allows users to:

* 🔐 Sign a PDF document using a private key
* ✅ Verify the authenticity of the signed PDF using a public key
* ⚠️ Detect any tampering or modification in the document

---

## 🎯 Objective

To demonstrate the use of cryptography in securing documents by implementing:

* Digital signatures
* Public-key cryptography
* Hashing techniques

---

## 🧠 Key Concepts Used

* **Digital Signature Algorithm (DSA)**
* **Public Key Cryptography**
* **Hashing (SHA-256)**
* **Data Integrity Verification**

---

## ⚙️ Technologies Used

* **Python 3**
* **Cryptography Library**
* **Hashlib (SHA-256)**
* **PyPDF2 (optional for PDF handling)**

---

## 📁 Project Structure

```
PDF_Signature_Project/
│
├── keygen.py          # Generates public and private keys
├── sign_pdf.py        # Signs the PDF using private key
├── verify_pdf.py      # Verifies the PDF using public key
│
├── private_key.pem    # Private key (generated)
├── public_key.pem     # Public key (generated)
├── signature.sig      # Digital signature file
├── sample.pdf         # Input PDF file
│
└── README.md          # Project documentation
```

---

## 🔑 How It Works

### 1️⃣ Key Generation

* A **private key** and **public key** are generated using DSA.
* Private key is kept secret.
* Public key is shared for verification.

---

### 2️⃣ Signing Process

1. The PDF file is read as binary data.
2. A **SHA-256 hash** of the PDF is created.
3. The hash is signed using the **private key**.
4. The signature is saved in a file (`signature.sig`).

---

### 3️⃣ Verification Process

1. The PDF is hashed again using SHA-256.
2. The stored signature is loaded.
3. The **public key** is used to verify the signature.
4. If hashes match → ✅ VALID
5. If modified → ❌ INVALID

---

## 🚀 Setup Instructions

### Step 1: Install Python

Download and install Python from the official website.

---

### Step 2: Install Required Libraries

Open Command Prompt and run:

```
pip install cryptography PyPDF2
```

---

### Step 3: Run the Project

#### Generate Keys

```
python keygen.py
```

#### Sign the PDF

```
python sign_pdf.py
```

#### Verify the PDF

```
python verify_pdf.py
```

---

## 🧪 Testing the Project

### ✅ Case 1: Original PDF

* Run verification
* Output:

```
Signature is VALID (PDF not tampered)
```

---

### ❌ Case 2: Modified PDF

* Open the PDF and make small changes

* Run verification again

* Output:

```
Signature is INVALID (PDF modified)
```

---

## 📊 Advantages

* Ensures **data integrity**
* Provides **authentication**
* Detects **unauthorized modifications**
* Simple and easy to implement

---

## ⚠️ Limitations

* Does not embed signature inside PDF (external file used)
* Requires both signature and public key for verification

---

## 🔮 Future Enhancements

* Add **GUI interface (Tkinter)**
* Embed signature directly inside PDF
* Support multiple file formats
* Add timestamping

---

## 🎓 Conclusion

This project demonstrates how digital signatures can be used to ensure the authenticity and integrity of PDF documents using cryptographic techniques. It highlights the practical application of DSA in real-world security systems.

---

## 👨‍💻 Author

* Name: *Jil Ramani , Pratham Patel*
* Course: B.E. IT (sem-6)
* Subject: Cryptography and Network Security

---

## 📎 Note

Keep the **private key secure**. If it is exposed, anyone can sign documents on your behalf.

---
