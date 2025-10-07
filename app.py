from flask import Flask, request, render_template_string

app = Flask(__name__)

# HTML template ฝังไว้ในไฟล์เดียว
html = """
<!DOCTYPE html>
<html lang="th">
<head>
    <meta charset="UTF-8">
    <title>คำนวณภาษี 7%</title>
    <style>
        body {
            font-family: Tahoma, sans-serif;
            background-color: #f0f8ff;
            text-align: center;
            margin-top: 50px;
        }
        .box {
            background: white;
            padding: 20px;
            border-radius: 15px;
            width: 300px;
            margin: auto;
            box-shadow: 0px 4px 10px rgba(0,0,0,0.2);
        }
        input {
            padding: 8px;
            width: 90%;
            margin-bottom: 10px;
        }
        button {
            padding: 10px;
            width: 100%;
            background: #007bff;
            color: white;
            border: none;
            border-radius: 8px;
            cursor: pointer;
        }
        button:hover {
            background: #0056b3;
        }
        .result {
            margin-top: 15px;
            font-weight: bold;
            color: green;
        }
    </style>
</head>
<body>
    <div class="box">
        <h2>คำนวณภาษีมูลค่าเพิ่ม 7%</h2>
        <form method="post">
            <input type="number" step="0.01" name="price" placeholder="กรอกราคาสินค้า" required>
            <button type="submit">คำนวณ</button>
        </form>
        {% if price is not none %}
            <div class="result">
                ราคาสินค้า: {{ price }} บาท <br>
                ภาษี 7%: {{ tax }} บาท <br>
                ราคารวม: {{ total }} บาท
            </div>
        {% endif %}
    </div>
</body>
</html>
"""

@app.route("/", methods=["GET", "POST"])
def index():
    price = None
    tax = None
    total = None

    if request.method == "POST":
        try:
            price = float(request.form["price"])
            tax = round(price * 0.07, 2)
            total = round(price + tax, 2)
        except:
            price = tax = total = None

    return render_template_string(html, price=price, tax=tax, total=total)

if __name__ == "__main__":
    app.run(debug=True)
