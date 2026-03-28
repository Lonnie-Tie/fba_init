# hs_ccp

本仓库为**前后端分离**的全栈项目：后端基于 [FastAPI Best Architecture](https://github.com/fastapi-practices/fastapi_best_architecture)（FBA），前端为基于 [Vben Admin](https://github.com/vbenjs/vue-vben-admin) 的 Vue 3 + Ant Design Vue 管理端（`web-antdv-next`），与 FBA 官方配套 UI 思路一致。

## 项目结构

| 目录 | 说明 |
|------|------|
| `api/` | Python 后端：FastAPI、SQLAlchemy 2、插件化、Celery 异步任务、Redis、可选 MySQL 8 / PostgreSQL 16 等 |
| `ui/` | 前端 Monorepo（pnpm + Turbo + Vite），业务应用在 `ui/apps/web-antdv-next` |

更细的说明见各子目录文档：`api/README.zh-CN.md`、`api/backend/README.md`、`ui/README.md`。

## 技术栈概览

**后端（`api/`）**

- Python 3.10+
- FastAPI、Granian（ASGI）、Pydantic v2
- 异步数据库（asyncmy / asyncpg 等）、Alembic 迁移
- Redis、Celery、RabbitMQ（任务与消息）
- 可观测性：OpenTelemetry、Prometheus 等（依赖见 `api/pyproject.toml`）

**前端（`ui/`）**

- Node.js 22.x（见 `ui/.node-version`）
- Vue 3、Vite、Pinia、Ant Design Vue
- 开发默认 API 基址：`http://localhost:8000`（见 `ui/apps/web-antdv-next/.env.development`）

## 环境依赖

运行完整功能前，请自备：

- **数据库**：MySQL 或 PostgreSQL（与 `api/backend/.env` 中 `DATABASE_TYPE` 一致）
- **Redis**
- **RabbitMQ**（若使用 Celery 等任务相关能力）

也可用 `api/docker-compose.yml` 在 `api/` 目录下拉起官方编排的中间件与服务（端口与卷配置以该文件为准）。

## 快速开始

### 1. 后端

```bash
cd api
# 推荐使用 uv（与仓库 uv.lock 一致）
uv sync
# 复制并编辑环境变量（勿将含密钥的 .env 提交到版本库）
copy backend\.env.example backend\.env   # Windows；Linux/macOS: cp backend/.env.example backend/.env
# 数据库迁移、首次初始化等见 FBA 官方文档；可用 fba 子命令辅助
uv run fba --help
# 在 api 目录启动 API（默认地址见 CLI 输出，常见为 8000）
uv run fba run
```

也可进入 `api/backend` 后执行 `python run.py`，便于在 IDE 中调试（Granian 热重载，默认 `127.0.0.1:8000`）。Celery Worker / Beat / Flower 等见 `fba` 相关子命令。

### 2. 前端

```bash
cd ui
pnpm install
# 仅启动 Ant Design Vue 应用
pnpm run dev --filter=@vben/web-antdv-next
```

浏览器访问开发服务器地址（默认端口见 `VITE_PORT`，一般为 `5173`）。若后端未监听 `8000`，请同步修改 `ui/apps/web-antdv-next/.env.development` 中的 `VITE_GLOB_API_URL`。

## 文档与许可

- FBA 总览与架构说明：[官方文档](https://fastapi-practices.github.io/fastapi_best_architecture_docs/)
- 前端快速上手：[前端文档 - Quick Start](https://fastapi-practices.github.io/fastapi_best_architecture_docs/frontend/summary/quick-start.html)
- 许可：`api/LICENSE`、`ui/LICENSE`（均为 MIT）
