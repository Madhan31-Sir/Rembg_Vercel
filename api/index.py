from flask import Flask, request, send_file, Response
from rembg import remove
from PIL import Image
import io

app = Flask(__name__)

@app.route('/', defaults={'path': ''})
@app.route('/<path:path>', methods=['GET', 'POST'])
def catch_all(path):
    # Hanya izinkan request POST
    if request.method != 'POST':
        return Response("Metode tidak diizinkan. Gunakan POST.", status=405)

    # 1. Cek apakah ada file 'file' dalam request
    if 'file' not in request.files:
        return Response("Tidak ada file. Kirim file dalam form-data dengan key 'file'.", status=400)

    file = request.files['file']

    # 2. Cek jika tidak ada file yang dipilih
    if file.filename == '':
        return Response("File tidak dipilih.", status=400)

    try:
        # 3. Baca file input
        input_data = file.read()

        # 4. Proses dengan rembg
        output_data = remove(input_data)

        # 5. Siapkan untuk dikirim kembali
        # Buat file 'in-memory' menggunakan io.BytesIO
        return send_file(
            io.BytesIO(output_data),
            mimetype='image/png',
            as_attachment=True,
            download_name='removed-bg.png'
        )
    except Exception as e:
        # Tangani jika file yang di-upload bukan gambar
        return Response(f"Error memproses gambar: {str(e)}", status=500)