"""
3D 建筑编辑器 · 个人网站（本地运行，无需登录，打开即用）

用法:
    python serve.py                       # 仅本机访问 http://127.0.0.1:8188
    python serve.py --host 0.0.0.0        # 局域网共享（其他人也能访问）
    python serve.py --port 9000           # 自定义端口

原理:
    - /                -> 个人网站首页
    - /editor          -> 全屏 3D 建筑编辑器
    - /pascal-editor/..-> 编辑器 SPA（内部引用 /icons /items /material 等绝对路径资产）
"""
import argparse
import sys
from pathlib import Path

from aiohttp import web

# 编辑器静态资源目录（复用项目内的 pascal-editor-ui，不复制）
EDITOR_DIR = Path(__file__).resolve().parent.parent / "ComfyUI-PascalEditor" / "pascal-editor-ui"
# 编辑器资产前缀（必须与 SPA 内部绝对路径一致）
ASSET_PREFIXES = ["icons", "audios", "items", "demos", "fonts", "hdri", "material"]
STATIC_EXTS = (
    ".js", ".css", ".png", ".jpg", ".jpeg", ".gif", ".ico",
    ".txt", ".map", ".woff", ".woff2", ".ttf", ".svg",
    ".json", ".webp", ".glb", ".gltf", ".hdr", ".mp3", ".ktx2", ".wasm",
)

SITE_DIR = Path(__file__).resolve().parent


def _safe(path: str) -> bool:
    return ".." not in path and not path.startswith("/") and "\\" not in path


# ---------------------------------------------------------------
# 站点页面
# ---------------------------------------------------------------
async def index(request: web.Request) -> web.Response:
    f = SITE_DIR / "index.html"
    return web.FileResponse(f) if f.exists() else web.Response(text="site not found", status=404)


async def editor_page(request: web.Request) -> web.Response:
    f = SITE_DIR / "editor.html"
    return web.FileResponse(f) if f.exists() else web.Response(text="editor page not found", status=404)


async def api_health(request: web.Request) -> web.Response:
    return web.json_response({
        "status": "ok",
        "name": "Small Architecture Exercise",
        "editor_ready": EDITOR_DIR.is_dir(),
    })


# ---------------------------------------------------------------
# 编辑器静态资源路由（SPA 回退 + 资产目录）
# ---------------------------------------------------------------
async def editor_static(request: web.Request) -> web.Response:
    path = request.match_info.get("path", "")
    if not _safe(path):
        return web.Response(text="Invalid path", status=400)
    target = EDITOR_DIR / path
    if target.is_dir():
        idx = target / "index.html"
        if idx.exists():
            return web.FileResponse(idx)
    if target.is_file():
        return web.FileResponse(target)
    # SPA 回退：无扩展名的路由请求一律返回 index.html
    if not any(path.endswith(e) for e in STATIC_EXTS) and not path.endswith(".html"):
        f = EDITOR_DIR / "index.html"
        if f.exists():
            return web.FileResponse(f, headers={"Cache-Control": "no-store"})
    return web.Response(text="File not found", status=404)


def _make_asset_handler(prefix: str):
    async def handler(request: web.Request) -> web.Response:
        path = request.match_info.get("path", "")
        if not _safe(path):
            return web.Response(text="Invalid path", status=400)
        f = EDITOR_DIR / prefix / path
        if f.is_file():
            return web.FileResponse(f)
        return web.Response(text="File not found", status=404)
    return handler


# ---------------------------------------------------------------
# 站点自身静态资源（css/js）
# ---------------------------------------------------------------
async def site_static(request: web.Request) -> web.Response:
    prefix = request.match_info.get("prefix", "")
    path = request.match_info.get("path", "")
    if not _safe(path):
        return web.Response(text="Invalid path", status=400)
    f = SITE_DIR / prefix / path
    if f.is_file():
        return web.FileResponse(f)
    return web.Response(text="File not found", status=404)


# ---------------------------------------------------------------
# 入口
# ---------------------------------------------------------------
def main() -> None:
    ap = argparse.ArgumentParser(description="3D 建筑编辑器个人网站")
    ap.add_argument("--host", default="127.0.0.1", help="监听地址，0.0.0.0 允许局域网访问")
    ap.add_argument("--port", type=int, default=8188)
    args = ap.parse_args()

    if not EDITOR_DIR.is_dir():
        print(f"[ERROR] 未找到编辑器资源目录: {EDITOR_DIR}")
        print("        请确认目录结构为: 项目根/ComfyUI-PascalEditor/pascal-editor-ui")
        sys.exit(1)

    app = web.Application()
    app.router.add_get("/", index)
    app.router.add_get("/editor", editor_page)
    app.router.add_get("/api/health", api_health)
    app.router.add_get("/pascal-editor", editor_static)
    app.router.add_get("/pascal-editor/{path:.*}", editor_static)
    for p in ASSET_PREFIXES:
        app.router.add_get(f"/{p}/{{path:.*}}", _make_asset_handler(p))
    app.router.add_get("/{prefix:css|js}/{path:.*}", site_static)

    host_display = "127.0.0.1" if args.host == "0.0.0.0" else args.host
    url = f"http://{host_display}:{args.port}/"
    print("=" * 56)
    print("  3D 建筑编辑器 · 个人网站已启动")
    print(f"  访问地址: {url}")
    if args.host == "0.0.0.0":
        print("  局域网共享模式: 同一网络下的设备可通过本机 IP 访问")
    print("  无需登录，打开即用。按 Ctrl+C 停止")
    print("=" * 56)
    web.run_app(app, host=args.host, port=args.port, print=None)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        sys.exit(0)
