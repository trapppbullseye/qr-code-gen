from flask import Flask, jsonify, render_template
app = Flask(__name__)
@app.route('/') def index(): return render_template('index.html', name="qr-code-gen", desc="QR code generator with download as PNG")
@app.route('/api/health') def health(): return jsonify({"app":"qr-code-gen","status":"ok"})
if __name__ == '__main__': app.run(port=5000)
