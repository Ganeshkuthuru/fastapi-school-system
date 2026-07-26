# FastAPI School Management System

基于 FastAPI 开发的学校管理系统后台项目。

项目实现了用户注册、登录认证、JWT 鉴权、用户权限控制以及学校信息管理等功能。

同时使用 Docker 完成项目容器化部署，实现 FastAPI + MySQL 一键启动。


## 技术栈

### 后端

- Python 3.10
- FastAPI
- SQLAlchemy
- Pydantic
- PyJWT / python-jose
- PyMySQL


### 数据库

- MySQL 8.0


### 工程化

- Docker
- Docker Compose
- Pytest
- Git


## 项目功能


### 用户模块

- 用户注册
- 用户登录
- JWT Token 认证
- 获取当前登录用户信息


### 权限管理

基于用户角色实现权限控制：

- 普通用户
    - 登录系统
    - 访问基础接口

- 管理员
    - 用户删除
    - 学校信息管理


### 学校管理模块

实现学校信息 CRUD：

- 查询学校列表
- 创建学校信息
- 修改学校信息
- 删除学校信息


### 异常处理

统一处理：

- 请求参数校验异常
- HTTP异常
- 系统异常


### 日志系统

记录：

- 请求路径
- 请求方法
- 响应状态码
- 请求耗时
- 数据库操作日志


## 项目结构

fastapi_demo

├── config # 配置管理
│
├── models # 数据库模型
│
├── schemas # Pydantic数据模型
│
├── routers # API路由
│
├── services # 业务逻辑层
│
├── utils # 工具类
│
├── tests # 测试代码
│
├── Dockerfile # Docker镜像配置
│
├── docker-compose.yml # Docker服务编排
│
├── database.py # 数据库连接
│
├── main.py # 项目入口
│
├── requirements.txt # 项目依赖
│
└── .env # 环境变量配置




## 环境要求

- Python >= 3.10
- Docker
- Docker Compose


## 本地运行

## 1. 克隆项目


```bash
git clone https://github.com/lyc43/fastapi-school-system.git
```
进入项目目录：
cd fastapi-school-system


## 2. 创建虚拟环境

Windows:

python -m venv venv

激活环境：

venv\Scripts\activate

## 3. 安装依赖
pip install -r requirements.txt

## 4. 配置环境变量

创建 .env 文件：

SECRET_KEY=fastapi_demo_secret

ALGORITHM=HS256


MYSQL_HOST=localhost
MYSQL_PORT=3306
MYSQL_USER=root
MYSQL_PASSWORD=123456
MYSQL_DB=school_db

## 5. 启动项目
uvicorn main:app --reload

访问：

http://127.0.0.1:8000

接口文档：

http://127.0.0.1:8000/docs
Docker部署

项目支持 Docker Compose 一键启动。

启动：

docker compose up --build

启动成功后：

FastAPI:

http://127.0.0.1:8000

Swagger接口文档：

http://127.0.0.1:8000/docs

停止服务：
docker compose down

Docker架构
        Client

          |

          |

    FastAPI Container

          |

          |

    MySQL Container


包含：

fastapi_school
school_mysql

## 测试

运行测试：
pytest

测试结果：
13 passed

测试覆盖：

用户注册测试
登录测试
JWT认证测试
权限测试
学校CRUD测试

## API 示例

用户注册

POST
/register

请求：

{
    "username": "test",
    "password": "123456"
}

用户登录

POST
/login

返回：

{
    "access_token": "xxxxx",
    "token_type": "bearer"
}

获取学校列表

GET
/school

需要：
Authorization: Bearer token

## 项目特点
基于 FastAPI 构建高性能异步 Web API
使用 JWT 实现无状态身份认证
使用 RBAC 思想实现权限控制
使用 SQLAlchemy 管理数据库操作
使用 Docker 完成生产环境部署
使用 Pytest 保证接口稳定性

## 后续优化方向:
增加 Redis 缓存
增加日志持久化
增加接口限流
增加 CI/CD 自动部署
增加 Vue 管理后台

## Author
babu