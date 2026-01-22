from flask import Flask, jsonify, request

app = Flask(__name__)

# GET /calls?codec=G.729&min_duration=100 – lọc cuộc gọi
@app.route('/calls', methods=['GET'])
def get_filtered_calls():
    codec = request.args.get('codec')          # Query string: ?codec=...
    min_duration = request.args.get('min_duration', type=int)  # ?min_duration=100

    # Dữ liệu mẫu (sau này thay bằng query DB)
    calls = [
        {"id": 1, "caller": "0987...", "callee": "0123...", "codec": "G.729", "duration": 300},
        {"id": 2, "caller": "0903...", "callee": "0912...", "codec": "OPUS", "duration": 600},
        {"id": 3, "caller": "0888...", "callee": "1800...", "codec": "G.711", "duration": 45}
    ]

    # Lọc theo query params
    filtered = calls
    if codec:
        filtered = [c for c in filtered if c["codec"] == codec]
    if min_duration:
        filtered = [c for c in filtered if c["duration"] >= min_duration]

    return jsonify({"total": len(filtered), "calls": filtered}), 200

# POST /calls – lưu cuộc gọi mới (nhận JSON body)
@app.route('/calls', methods=['POST'])
def create_call():
    data = request.get_json()
    if not data or 'caller' not in data or 'callee' not in data:
        return jsonify({"error": "Thiếu caller hoặc callee"}), 400

    # Giả lập lưu DB (sau này thay bằng insert thật)
    new_call = {
        "id": 4,
        "caller": data["caller"],
        "callee": data["callee"],
        "codec": data.get("codec", "G.711"),
        "duration": data.get("duration", 0),
        "cost": data.get("cost", 0.0),
        "created_at": datetime.now().isoformat()
    }

    return jsonify(new_call), 201  # 201 Created

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
