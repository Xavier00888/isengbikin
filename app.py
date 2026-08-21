from flask import Flask, request
from flask_cors import CORS # This allows your HTML file to talk to Python

app = Flask(__name__)
CORS(app) 

@app.route('/submit', methods=['POST'])
def handle_form():
    # Grabs the text typed into the box
    pertanyaan = request.form.get('pesanuser')
    
    # Saves it to a text file in your folder
    if pertanyaan:
        with open("pertanyaan_log.txt", "a") as file:
            file.write(f"Pertanyaan Baru: {pertanyaan}\n")
        return """
        <h2 style="font-family: sans-serif;">Terima kasih! Pertanyaanmu berhasil disimpan.</h2>
        <button onclick="history.back()" style="padding: 10px; background: crimson; color: white; border: none; border-radius: 8px; cursor: pointer;">
            Kembali ke Halaman Utama
        </button>
        """
    
    return "Error: Form kosong."

if __name__ == '__main__':
    # Starts the server on port 5000
    app.run(port=5000, debug=True)