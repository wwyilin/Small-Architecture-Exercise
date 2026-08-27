# Small Architecture Exercise · 3D 建筑编辑器

> 轻松愉快地构建一个小的建筑，满足你的休闲时光。

一个完整的 **3D 建筑设计编辑器** 项目，包含三部分：

| 目录 | 说明 |
|------|------|
| [`ComfyUI-PascalEditor/`](ComfyUI-PascalEditor/) | ComfyUI 插件：在节点内设计建筑，运行工作流时自动截取 3D 画面输出为图片 |
| [`site/`](site/) | 独立网页版网站（无需 ComfyUI），本地运行、打开即用 |
| [`homepage/`](homepage/) | 个人主页（Apple 风格单文件网站） |

---

## 🏗️ ComfyUI 插件（ComfyUI-PascalEditor）

一个将 3D 建筑编辑器直接集成到 ComfyUI 工作流中的插件：在节点内设计建筑（墙体、楼板、屋顶、门窗、家具、材质、光照），运行工作流时自动截取 3D 视口画面输出为图片，可直接用于 img2img、ControlNet 等下游 AI 节点。

### 功能特性

- **完整的 3D 建筑编辑器** — 在 ComfyUI 节点中直接创建和编辑建筑、墙体、地板、天花板、屋顶、门窗、楼梯、围栏和区域
- **截图输出** — 运行工作流时自动捕获当前 3D 视口画面作为 IMAGE 输出，可直接用于 img2img、ControlNet 等
- **可配置分辨率** — 节点上的 width/height 控制输出图片大小（中心裁切 + LANCZOS 缩放，不拉伸变形）
- **3D 模型导出** — 通过节点按钮导出 GLB、STL 或 OBJ 格式的 3D 模型
- **场景保存和加载** — 将建筑布局保存为 JSON 文件，随时重新加载
- **全屏模式** — 在全屏对话框中打开编辑器，获得更好的编辑体验
- **顶部菜单** — ComfyUI 顶部菜单栏快捷访问按钮
- **可折叠 UI** — 侧边栏和工具栏可折叠/拖拽，最大化视口空间

### 安装

将此仓库克隆到 ComfyUI 的 `custom_nodes` 目录：

```bash
cd ComfyUI/custom_nodes
git clone https://github.com/wwyilin/Small-Architecture-Exercise.git
```

重启 ComfyUI，**Small Architecture Exercise** 节点将出现在 `Small Architecture` 分类下。

### 使用方法

1. 将 **Small Architecture Exercise** 节点添加到工作流
2. 在嵌入的 3D 编辑器中设计建筑
3. 将 `image` 输出连接到下游节点（如 Preview Image、img2img、ControlNet）
4. 运行工作流 — 当前视口画面会自动捕获并输出

#### 节点按钮

| 按钮 | 功能 |
|------|------|
| Export GLB | 下载 GLB 格式的 3D 模型 |
| Export STL | 下载 STL 格式的 3D 模型 |
| Export OBJ | 下载 OBJ 格式的 3D 模型 |
| Save Build | 将当前场景保存为 JSON 文件 |
| Load Build | 加载之前保存的 JSON 场景 |
| Fullscreen | 在全屏对话框中打开编辑器 |

#### 直接访问

通过浏览器直接访问：`http://127.0.0.1:8188/pascal-editor/`

> 提示：无需 ComfyUI 也可独立运行网页版，见下方「独立网页版」。

## 🌐 独立网页版网站（site/）

一个**本地运行、打开即用**的个人网站，无需部署、无需登录：

- 🏠 首页：项目展示（功能特性、关于、GitHub 链接）
- 🏗️ 编辑器：一键进入完整的 3D 建筑设计编辑器

### 快速开始

```bash
cd site
python serve.py
```

浏览器打开 **http://127.0.0.1:8188** 即可进入网站，点击「立即开始创作」进入 3D 编辑器。

### 局域网共享

```bash
python serve.py --host 0.0.0.0
```

同一 WiFi / 局域网下的其他设备，用你电脑的局域网 IP 访问（查看 IP：Windows 用 `ipconfig`，macOS/Linux 用 `ifconfig`）。

### 网站里可以做什么

- 🧱 搭建墙体、楼板、屋顶、门窗、楼梯、围栏、区域
- 🛋️ 放置 145 个家具/物品模型
- 🎨 应用 7 大类（混凝土/织物/地板/皮革/金属/屋顶/木材）PBR 材质
- ☀️ 调整光照与 HDRI 环境
- 💾 保存 / 加载建筑场景（JSON）
- 📦 导出 GLB / STL / OBJ 3D 模型

> 编辑器本体复用 `ComfyUI-PascalEditor/pascal-editor-ui`，请保持目录结构不变。

## 👤 个人主页（homepage/）

仿照 Apple 设计风格的单文件个人主页：毛玻璃导航、亮/暗模式自适应、卡片式布局、滚动动画，内置编辑功能（浏览器直接改内容，支持导出/导入 JSON）。

```bash
cd homepage
python -m http.server 8080
# 浏览器打开 http://127.0.0.1:8080
```

---

## 开发

### 环境要求

- Node.js 18+
- Python 3.9+

### 构建插件扩展

```bash
cd ComfyUI-PascalEditor
npm install
npm run build
```

## 关于

- 产品名：Small Architecture Exercise
- 作者：王依林
- 版本：1.0.0
- 许可证：MIT

## 开源合规

本产品集成了开源 3D 建筑编辑器内核（MIT 许可）与社区插件（MIT 许可），
并在 `ComfyUI-PascalEditor/THIRD_PARTY_NOTICES.md` 中按协议要求保留了原作者版权声明。
产品品牌、Logo、文档及集成层代码均为独立原创，版权归王依林所有。
