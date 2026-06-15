from flask import Flask, request, jsonify
from cipher.playfair import PlayFairCipher

app = Flask(__name__) 

# Khởi tạo đối tượng mã hóa Playfair
playfair_cipher = PlayFairCipher()

@app.route('/api/playfair/creatematrix', methods=['POST'])
def playfair_creatematrix():
    data = request.get_json()
    key = data.get('key', '')
    playfair_matrix = playfair_cipher.create_playfair_matrix(key)
    # Sửa key trả về thành "matrix" để khớp với UI chờ nhận
    return jsonify({"matrix": playfair_matrix})

@app.route('/api/playfair/encrypt', methods=['POST'])
def playfair_encrypt():
    data = request.get_json()
    
    # ĐÃ SỬA: Lấy đúng key 'message' được truyền lên từ giao diện UI
    text = data.get('message', '') 
    key = data.get('key', '')
    
    playfair_matrix = playfair_cipher.create_playfair_matrix(key)
    
    # Sửa key trả về thành "encrypted_message" để khớp với UI
    return jsonify({'encrypted_message': playfair_cipher.playfair_encrypt(text, playfair_matrix)})

@app.route('/api/playfair/decrypt', methods=['POST'])
def playfair_decrypt():
    data = request.get_json()
    
    # ĐÃ SỬA: Lấy đúng key 'ciphertext' được truyền lên từ giao diện UI
    text = data.get('ciphertext', '')
    key = data.get('key', '')
    
    playfair_matrix = playfair_cipher.create_playfair_matrix(key)
    
    # Sửa key trả về thành "decrypted_message" để khớp với UI
    return jsonify({'decrypted_message': playfair_cipher.playfair_decrypt(text, playfair_matrix)})

if __name__ == '__main__':
    app.run(host="0.0.0.0", port=5000, debug=True)