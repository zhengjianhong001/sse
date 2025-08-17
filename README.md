# SSE (Server-Sent Events) 实时数据推送示例

这是一个使用 Flask 和 Server-Sent Events (SSE) 技术实现的实时数据推送示例项目。项目演示了如何通过 SSE 协议从服务器向客户端推送实时数据。

## 🚀 功能特性

- **实时数据推送**: 每秒向客户端推送随机数据
- **跨域支持**: 内置 CORS 支持，支持跨域访问
- **连接管理**: 自动跟踪和管理客户端连接
- **状态监控**: 提供状态检查接口，可查看活跃客户端数量
- **优雅关闭**: 支持优雅关闭服务器，清理资源
- **错误处理**: 完善的错误处理和异常捕获

## 🛠️ 技术栈

- **后端**: Python 3.7+
- **Web框架**: Flask 3.1.1
- **跨域支持**: Flask-CORS 6.0.1
- **前端**: 原生 JavaScript + HTML5

## 📁 项目结构

```
sse/
├── sse.py              # Flask SSE 服务器
├── sse.html            # 前端页面
├── requirements.txt    # Python 依赖包
└── README.md          # 项目说明文档
```

## 🔧 安装和启动

### 1. 环境要求

- Python 3.7 或更高版本
- pip 包管理器

### 2. 安装依赖

```bash
# 克隆或下载项目到本地
cd sse

# 安装 Python 依赖包
pip install -r requirements.txt
```

### 3. 启动服务器

```bash
# 启动 SSE 服务器
python sse.py
```

启动成功后，您将看到以下输出：
```
SSE服务器启动中...
访问 http://127.0.0.1:5000 查看页面
SSE端点: http://127.0.0.1:5000/sse
状态检查: http://127.0.0.1:5000/status
按 Ctrl+C 停止服务器
 * Serving Flask app 'sse'
 * Debug mode: on
 * Running on http://127.0.0.1:5000
```

### 4. 访问应用

- **主页面**: http://127.0.0.1:5000
- **SSE端点**: http://127.0.0.1:5000/sse
- **状态检查**: http://127.0.0.1:5000/status

## 📖 API 接口说明

### 1. 主页面 (GET /)
提供 SSE 演示页面，显示实时推送的数据。

### 2. SSE 端点 (GET /sse)
Server-Sent Events 端点，持续推送数据。

**响应格式**:
```
data: 数据更新: 42

data: 数据更新: 78

data: 数据更新: 15
```

### 3. 状态检查 (GET /status)
返回服务器状态信息。

**响应示例**:
```json
{
    "status": "running",
    "active_clients": 2,
    "shutdown_requested": false
}
```

## 🔍 工作原理

1. **客户端连接**: 浏览器通过 EventSource API 连接到 `/sse` 端点
2. **数据生成**: 服务器每秒生成一个随机数
3. **实时推送**: 通过 SSE 协议将数据推送给所有连接的客户端
4. **前端显示**: 浏览器接收数据并实时更新页面

## 🎯 使用场景

- 实时通知系统
- 股票价格更新
- 聊天应用
- 实时监控面板
- 社交媒体动态推送

## 🛡️ 安全特性

- CORS 跨域支持
- 连接状态监控
- 异常处理机制
- 资源清理机制

## 🚫 停止服务器

在终端中按 `Ctrl+C` 即可优雅停止服务器。

## 📝 开发说明

### 修改推送数据

在 `sse.py` 文件的 `generate_sse_events()` 函数中修改数据生成逻辑：

```python
def generate_sse_events():
    while not shutdown_event.is_set():
        # 在这里修改数据生成逻辑
        data = f"自定义数据: {your_data}"
        yield f"data: {data}\n\n"
        time.sleep(1)  # 修改推送间隔
```

### 添加新的 SSE 事件类型

```python
# 添加不同类型的事件
yield f"event: notification\ndata: 新消息\n\n"
yield f"event: update\ndata: 数据更新\n\n"
```

## 🤝 贡献

欢迎提交 Issue 和 Pull Request 来改进这个项目！

## 📄 许可证

本项目采用 MIT 许可证。

---

**数据来源**: 项目代码和配置信息基于当前工作目录中的文件内容生成。 