# FastAPI School Management System
# FastAPI 学校管理系统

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


```text
fastapi_demo

├── config
├── images
├── models
├── schemas
├── routers
├── services
├── utils
├── tests
├── Dockerfile
├── docker-compose.yml
├── database.py
├── main.py
└── requirements.txt
```




## 环境要求

- Python >= 3.10
- Docker
- Docker Compose


## 本地运行

1. 克隆项目


```bash
git clone https://github.com/lyc43/fastapi-school-system.git
```
进入项目目录：

```bash
cd fastapi-school-system
```


2. 创建虚拟环境

Windows:

```bash
python -m venv venv
```

激活环境：

```bash
venv\Scripts\activate
```

3. 安装依赖

```bash
pip install -r requirements.txt
```

4. 配置环境变量

创建 .env 文件：

SECRET_KEY=fastapi_demo_secret

ALGORITHM=HS256


MYSQL_HOST=localhost
MYSQL_PORT=3306
MYSQL_USER=root
MYSQL_PASSWORD=123456
MYSQL_DB=school_db

5. 启动项目

```bash
uvicorn main:app --reload
```

访问：

http://127.0.0.1:8000

接口文档：

http://127.0.0.1:8000/docs

## Docker部署

项目支持 Docker Compose 一键启动。

启动：

```bash
docker compose up --build
```

启动成功后：

查看运行状态：

```bash
docker compose ps
```

FastAPI:

```
http://127.0.0.1:8000
```

Swagger接口文档：

```
http://127.0.0.1:8000/docs
```

停止服务：

```bash
docker compose down
```

Docker架构

```text
        Client

          |

    FastAPI Container

          |

    MySQL Container
```


包含：

fastapi_school,
school_mysql

## 测试

当前测试环境使用本地 MySQL。

运行测试：
pytest

测试结果：
13 passed

测试覆盖：

- 用户注册
- 登录认证
- JWT鉴权
- 权限控制
- 学校CRUD

## API 示例

用户注册

POST
/register

请求：

```json
{
    "username": "test",
    "password": "123456"
}
```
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
/school/list

需要：
Authorization: Bearer token


## 项目截图

### Swagger API 文档
![Swagger](images/swagger.png)
### Docker启动日志

![Docker Running](images/docker.png)


## 项目亮点

- 使用 JWT 实现无状态身份认证
- 使用 bcrypt 对用户密码进行加密存储
- 使用 SQLAlchemy ORM 管理数据库操作
- 使用 Docker Compose 统一开发环境
- 使用 pytest 对核心业务接口进行测试


## Author
babu (GitHub: lyc43)