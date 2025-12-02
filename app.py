import json
import requests
from flask import Flask, request, jsonify, send_file

app = Flask(__name__, static_url_path='', static_folder='.', template_folder='.')

@app.route('/')
def home():
    return send_file('index.html')

@app.route('/proxy_request', methods=['POST'])
def proxy_request():
    try:
        frontend_data = request.json
        api_key = request.headers.get('Authorization')
        
        # 阿里云地址
        aliyun_url = "https://dashscope.aliyuncs.com/api/v1/services/aigc/multimodal-generation/generation"
        
        headers = {
            "Content-Type": "application/json",
            "Authorization": api_key
        }

        print(f"🔄 正在请求阿里云... 模型: {frontend_data.get('model')}")

        # 发送请求
        resp = requests.post(aliyun_url, headers=headers, json=frontend_data)
        
        print(f"📡 阿里云响应状态码: {resp.status_code}")
        
        # 【重点】如果出错，直接把错误内容打印在黑窗口
        if resp.status_code != 200:
            print("❌ 错误详情 (请把下面这行发给我):")
            print(resp.text) # 打印报错的正文
            return jsonify({"code": "AliyunError", "message": f"阿里云报错: {resp.text}"}), resp.status_code

        # 成功时返回 JSON
        return jsonify(resp.json())

    except Exception as e:
        print(f"❌ 服务器内部错误: {e}")
        return jsonify({"code": "ServerError", "message": str(e)}), 500

if __name__ == '__main__':
    print("✅ 调试服务已启动: http://127.0.0.1:5000")
    app.run(port=5000, debug=True)