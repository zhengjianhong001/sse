from flask import Flask, Response, send_from_directory
from flask_cors import CORS
import time
import random
import threading
import signal
import sys

app = Flask(__name__)
CORS(app)  # 启用CORS支持

# 全局变量用于控制SSE流
sse_clients = set()
shutdown_event = threading.Event()

def generate_sse_events():
    """生成SSE事件的生成器函数"""
    client_id = id(threading.current_thread())
    sse_clients.add(client_id)
    
    try:
        while not shutdown_event.is_set():
            data = f"数据更新: {random.randint(1, 100)}"
            yield f"data: {data}\n\n"
            time.sleep(1)
    except GeneratorExit:
        # 客户端断开连接
        pass
    finally:
        # 清理客户端记录
        sse_clients.discard(client_id)

@app.route('/')
def index():
    """提供HTML页面"""
    return send_from_directory('.', 'sse.html')

@app.route('/sse')
def sse():
    """SSE端点"""
    headers = {
        'Content-Type': 'text/event-stream',
        'Cache-Control': 'no-cache',
        'Connection': 'keep-alive',
        'Access-Control-Allow-Origin': '*',
        'Access-Control-Allow-Headers': 'Cache-Control'
    }
    
    def generate():
        try:
            for event in generate_sse_events():
                yield event
        except Exception as e:
            print(f"SSE生成器错误: {e}")
    
    return Response(generate(), headers=headers)

@app.route('/status')
def status():
    """状态检查端点"""
    return {
        'status': 'running',
        'active_clients': len(sse_clients),
        'shutdown_requested': shutdown_event.is_set()
    }

def signal_handler(signum, frame):
    """处理关闭信号"""
    print("\n正在关闭服务器...")
    shutdown_event.set()
    sys.exit(0)

if __name__ == '__main__':
    # 注册信号处理器
    signal.signal(signal.SIGINT, signal_handler)
    signal.signal(signal.SIGTERM, signal_handler)
    
    print("SSE服务器启动中...")
    print("访问 http://127.0.0.1:5000 查看页面")
    print("SSE端点: http://127.0.0.1:5000/sse")
    print("状态检查: http://127.0.0.1:5000/status")
    print("按 Ctrl+C 停止服务器")
    
    try:
        app.run(debug=True, host='127.0.0.1', port=5000)
    except KeyboardInterrupt:
        print("\n服务器已停止")