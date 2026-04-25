from flask import Flask, render_template, request

app = Flask(__name__)

# ---------- MODULAR INVERSE ----------
def mod_inverse(a, m):
    for x in range(1, m):
        if (a * x) % m == 1:
            return x


# ---------- CRT KEY GENERATION ----------
def crt_key(key):
    total = sum(ord(ch) for ch in key)

    m1, m2, m3 = 3, 5, 7

    r1 = total % m1
    r2 = total % m2
    r3 = total % m3

    M = m1 * m2 * m3  # 105

    M1 = M // m1
    M2 = M // m2
    M3 = M // m3

    y1 = mod_inverse(M1, m1)
    y2 = mod_inverse(M2, m2)
    y3 = mod_inverse(M3, m3)

    x = (r1*M1*y1 + r2*M2*y2 + r3*M3*y3) % M

    return x % 26   # final shift


# ---------- ENCRYPT ----------
def encrypt(text, key):
    shift = crt_key(key)

    result = ""
    for ch in text:
        if 'a' <= ch <= 'z':
            result += chr((ord(ch)-97 + shift) % 26 + 97)
        else:
            result += ch

    return result


# ---------- DECRYPT ----------
def decrypt(cipher, key):
    shift = crt_key(key)

    result = ""
    for ch in cipher:
        if 'a' <= ch <= 'z':
            result += chr((ord(ch)-97 - shift) % 26 + 97)
        else:
            result += ch

    return result


# ---------- ROUTE ----------
@app.route("/", methods=["GET", "POST"])
def home():
    result = ""

    if request.method == "POST":
        text = request.form["text"].lower()
        key = request.form["key"].lower()
        mode = request.form["mode"]

        if mode == "encrypt":
            result = encrypt(text, key)
        else:
            result = decrypt(text, key)

    return render_template("index.html", result=result)


# ---------- RUN ----------
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)