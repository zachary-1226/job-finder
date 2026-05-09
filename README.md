# 智能求职招聘与分享平台 (Job Finder)

这是一个简洁、现代、高效的求职招聘与内容分享系统。

## 项目简介
本项目由 Zachary 自主研发并维护，基于 Python 的现代 Web 框架 Django 开发，集成职位发布、简历投递、个人资料管理及博客社区于一体，为用户提供一站式、本地化的求职与招聘解决方案。

## 运行与部署

### 1. 安装依赖包
在控制台执行以下命令来安装项目依赖库：
```bash
pip install -r requirements.txt
```

### 2. 运行本地数据库迁移（可选）
如果您需要重置或初始化本地数据库，可以运行：
```bash
python run_jobfinder.py migrate
```

### 3. 启动本地服务
运行以下命令即可启动本地开发服务器：
```bash
python run_jobfinder.py runserver
```
启动成功后，您可以通过浏览器访问 `http://127.0.0.1:8000/` 体验平台全部功能。
