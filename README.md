# Vue 2 + FastAPI + MySQL Demo

一个用于学习 Vue 2 核心知识点的全栈演示项目。

## 目标

- 前端使用 Vue 2 展示组件拆分、props/events、`v-model`、computed、watch、路由和表单交互
- 后端使用 FastAPI 提供清晰的 CRUD API
- MySQL 用于持久化

## 目录

- `backend/` - FastAPI 服务
- `frontend/` - Vue 2 单页应用
- `docs/` - 讲解文档

## 本地启动

1. 准备 MySQL

请确保本机 MySQL 已启动，并且 `root` 密码为 `123456`。

2. 启动后端

后端请使用 `python3.12` 对应的环境运行。

```bash
cd backend
python3.12 -m venv .venv
.venv\\Scripts\\activate
pip install -r requirements.txt
copy .env.example .env
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

3. 启动前端

```bash
cd frontend
npm install
copy .env.example .env
npm run serve
```

后端默认地址：`http://localhost:8000`
前端默认地址：`http://localhost:8080`

## 局域网访问

如果要让同一台路由器下的另一台电脑访问，请这样做：

1. 在运行本项目的这台电脑上，确保后端监听 `0.0.0.0:8000`，前端监听 `0.0.0.0:8080`
2. 在 Windows 防火墙里放行 `8000` 和 `8080` 端口
3. 在这台电脑上执行 `ipconfig`，找到当前 Wi-Fi/以太网适配器的 IPv4 地址，例如 `192.168.1.23`
4. 在另一台电脑上访问：
   - 前端：`http://192.168.1.23:8080`
   - 后端：`http://192.168.1.23:8000/api/health`

## 使用方式

- 打开前端首页可以查看项目说明
- 进入“任务管理”页面后，可以新建、编辑、完成、删除任务
- 页面首次进入时可以点击“初始化示例数据”按钮，自动生成演示内容
- 如果后端未启动，页面会显示明确的错误提示

## 数据库是怎么生成的

数据库 `vue2_demo` 不是你手动先建出来的，而是后端启动时自动创建的。

具体链路是：

1. 你启动 `uvicorn main:app`
2. `backend/main.py` 导入 `app.db.session.init_db`
3. `backend/app/db/session.py` 在模块加载时先执行 `ensure_database()`
4. `ensure_database()` 连接到 MySQL 的系统库并执行 `CREATE DATABASE IF NOT EXISTS vue2_demo`
5. FastAPI 启动事件再执行 `Base.metadata.create_all(...)`，把 `tasks` 表创建出来

所以你看到数据库出现在 MySQL 里，实际发生在后端启动阶段。

## 学习点

- `Home` 页面用于讲解项目结构和 Vue 2 基础概念
- `TaskBoard` 页面用于演示完整 CRUD 流程
- `TaskForm`、`TaskList`、`TaskStats` 用于展示组件通信和状态拆分

## 接口

- `GET /api/health`
- `GET /api/tasks`
- `POST /api/tasks`
- `POST /api/tasks/seed`
- `PUT /api/tasks/{id}`
- `DELETE /api/tasks/{id}`
