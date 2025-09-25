# what2eat

一个帮助你快速决定“今天吃什么”的小应用。

- CLI：`what2eat recommend --quick --count 3`
- Web：`what2eat-web` → 打开 `http://127.0.0.1:5000/`
- 特性：筛选（菜系/口味/饮食/预算/餐次/快速）、历史去重、PWA、暗色主题

## 本地运行

```bash
python -m venv myenv
source myenv/bin/activate
pip install -e .
what2eat --help
what2eat-web
```

## Docker 部署

```bash
docker build -t what2eat:latest .
docker run -p 8080:8080 what2eat:latest
```

## Render 从 Git 仓库部署

1. 推送本仓库到 GitHub/GitLab
2. Render 控制台 → New → Web Service → 选择仓库
3. 平台读取 Dockerfile 自动构建，端口 8080

---
MIT License
