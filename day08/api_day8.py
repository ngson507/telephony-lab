from flask import Flask, jsonify, request

app = Flask(__name__)

# Endpoint GET / – trang chủ API
@app.route('/', methods=['GET'])
def hello():
    return jsonify({
        "message": "Xin chào! Đây là PBX API đầu tiên của Sơn (2026)",
        "status": "running"
    })

# Endpoint GET /calls – trả list cuộc gọi mẫu (sau này query từ DB)
@app.route('/calls', methods=['GET'])
def get_calls():
    calls = [
        {"id": 1, "caller": "0987654321", "callee": "0123456789", "codec": "G.729", "duration": 300, "cost": 2500.0},
        {"id": 2, "caller": "0903123456", "callee": "0912345678", "codec": "OPUS", "duration": 600, "cost": 6000.0},
        {"id": 3, "caller": "0888888888", "callee": "18001000", "codec": "G.711", "duration": 45, "cost": 600.0}
    ]
    return jsonify({
        "total": len(calls),
        "calls": calls
    })

# Endpoint POST /calls – nhận dữ liệu cuộc gọi mới (sau này lưu vào DB)
@app.route('/calls', methods=['POST'])
def create_call():
    data = request.get_json()
    if not data or 'caller' not in data or 'callee' not in data:
        return jsonify({"error": "Thiếu caller hoặc callee"}), 400
    
    new_call = {
        "id": 4,  # Sau này dùng DB tự tăng
        "caller": data['caller'],
        "callee": data['callee'],
        "codec": data.get('codec', 'G.711'),
        "duration": data.get('duration', 0),
        "cost": data.get('cost', 0.0)
    }
    return jsonify(new_call), 201

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)

