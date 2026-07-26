# 学校管理系统

一个基于 FastAPI + MySQL 的后台管理系统。

实现用户管理、JWT认证、管理员权限控制以及学校信息管理。


## 技术栈

- Python 3.10
- FastAPI
- SQLAlchemy
- MySQL
- Pydantic
- JWT
- pytest


## 项目功能

### 用户模块

- 用户注册
- 用户登录
- JWT身份认证
- 获取当前用户信息
- 用户列表查询
- 用户权限管理


### 权限模块

- 普通用户权限
- 管理员权限
- RBAC权限控制


### 学校模块

- 学校列表查询
- 学校详情查询
- 新增学校
- 修改学校
- 删除学校



## 项目结构
fastapi_demo

├── config # 配置管理
├── models # 数据库模型
├── schemas # 数据校验模型
├── routers # API路由
├── services # 业务逻辑
├── utils # 工具类
├── tests # 测试代码

├── database.py # 数据库连接
├── main.py # 项目入口
├── requirements.txt # 项目依赖
├── .env # 环境变量配置



## 环境要求

Python >= 3.10

MySQL >= 8.0



## 安装依赖

创建虚拟环境：

python -m venv venv

激活虚拟环境：

Windows:

venv\Scripts\activate

安装依赖：

pip install -r requirements.txt



## 环境配置

创建 .env 文件：

SECRET_KEY=fastapi_demo_secret

ALGORITHM=HS256

DB_USER=root
DB_PASSWORD=your_password
DB_HOST=localhost
DB_PORT=3306
DB_NAME=school_db




## 启动项目

运行：

uvicorn main:app --reload

启动成功：

访问：

http://127.0.0.1:8000

接口文档：

http://127.0.0.1:8000/docs



## API说明
# 用户登录

POST

/login

返回JWT Token：

{
    "access_token":"token",
    "token_type":"bearer"
}

# 获取当前用户

GET

/user/me

请求头：

Authorization: Bearer token



## 测试

执行：

pytest

测试结果：

13 passed

当前测试覆盖：

用户注册
用户登录
JWT认证
权限验证
学校CRUD



## 后续优化

计划：

Alembic数据库迁移
Docker部署
Redis缓存
Nginx部署
CI/CD自动测试