# 3D 建筑编辑器 · 个人网站

一个**本地运行、打开即用**的个人网站：
- 🏠 首页：项目展示（功能特性、关于、GitHub 链接）
- 🏗️ 编辑器：一键进入完整的 3D 建筑设计编辑器（墙体、楼板、屋顶、门窗、楼梯、家具、材质、光照等）
- 🚫 **无登录、无密码**：打开就能访问、就能用，无需部署、无需上线、无需联网

## 快速开始

```bash
cd site
python serve.py
```

浏览器打开 **http://127.0.0.1:8188** 即可进入网站，点击「立即开始创作」进入 3D 编辑器。

## 让其他人也能访问（局域网共享）

```bash
python serve.py --host 0.0.0.0
```

同一 WiFi / 局域网下的其他设备，用你电脑的局域网 IP 访问：
`http://你的IP:8188`（查看 IP：Windows 用 `ipconfig`，macOS/Linux 用 `ifconfig`）

想在外网访问则需要内网穿透（如 frp、Tailscale），本网站本身无需云端。

## 目录结构

```
site/
├── index.html        # 首页（项目展示 + 进入编辑器）
├── editor.html       # 编辑器页（全屏 iframe 加载编辑器）
├── css/style.css     # 首页样式
├── serve.py          # 本地服务器（静态 + 编辑器托管）
└── README.md
```

编辑器本体复用项目内的 `ComfyUI-PascalEditor/pascal-editor-ui`（约 56MB），无需复制。
请保持目录结构：

```
项目根/
├── site/                    # 本网站
└── ComfyUI-PascalEditor/
    └── pascal-editor-ui/    # 3D 编辑器资源（被 site 托管）
```

## 常用命令

| 命令 | 说明 |
|------|------|
| `python serve.py` | 本机访问（默认 8188 端口） |
| `python serve.py --host 0.0.0.0` | 局域网共享 |
| `python serve.py --port 9000` | 自定义端口 |
| `python serve.py --help` | 查看全部参数 |

## 网站里可以做什么

- 🧱 搭建墙体、楼板、屋顶、门窗、楼梯、围栏、区域
- 🛋️ 放置 145 个家具/物品模型
- 🎨 应用 7 大类（混凝土/织物/地板/皮革/金属/屋顶/木材）PBR 材质
- ☀️ 调整光照与 HDRI 环境
- 💾 保存 / 加载建筑场景（JSON）
- 📦 导出 GLB / STL / OBJ 3D 模型

## 修改网站内容

- 首页文字、功能卡片、关于介绍：直接改 `index.html`
- 配色、字体大小：改 `css/style.css` 顶部的 `:root` 变量
- 网站名：改 `index.html` 顶栏和 `serve.py` 里的提示文案

© 2026 Small Architecture Exercise · MIT License
