"""
Small Architecture Exercise 独立网页版服务器（无需安装 ComfyUI）

用法:
    python serve_standalone.py            # 默认 127.0.0.1:8188
    python serve_standalone.py --port 9000 --host 0.0.0.0   # 局域网共享

原理: 模拟插件 __init__.py 的路由结构:
  - /pascal-editor/...            -> pascal-editor-ui/ 静态文件 (SPA 回退)
  - /icons|audios|items|demos|fonts|hdri|material/... -> 对应资产根目录
打开浏览器访问:  http://127.0.0.1:8188/pascal-editor/
"""
import argparse
import sys
from pathlib import Path

from aiohttp import web

BASE = Path(__file__).resolve().parent / "pascal-editor-ui"
ASSET_PREFIXES = ["icons", "audios", "items", "demos", "fonts", "hdri", "material"]
STATIC_EXTS = (
    ".js", ".css", ".png", ".jpg", ".jpeg", ".gif", ".ico",
    ".txt", ".map", ".woff", ".woff2", ".ttf", ".svg",
    ".json", ".webp", ".glb", ".gltf", ".hdr", ".mp3", ".ktx2", ".wasm",
)


def _safe(path: str) -> bool:
    return ".." not in path and not path.startswith("/")


async def index(request: web.Request) -> web.Response:
    f = BASE / "index.html"
    return web.FileResponse(f) if f.exists() else web.Response(text="UI not found", status=404)


async def editor_static(request: web.Request) -> web.Response:
    path = request.match_info.get("path", "")
    if not _safe(path):
        return web.Response(text="Invalid path", status=400)
    target = BASE / path
    if target.is_dir():
        idx = target / "index.html"
        if idx.exists():
            return web.FileResponse(idx)
    if target.is_file():
        return web.FileResponse(target)
    # SPA 回退: 无扩展名的路由请求一律返回 index.html
    if not any(path.endswith(e) for e in STATIC_EXTS) and not path.endswith(".html"):
        f = BASE / "index.html"
        if f.exists():
            return web.FileResponse(f, headers={"Cache-Control": "no-store"})
    return web.Response(text="File not found", status=404)


def _make_asset_handler(prefix: str):
    async def handler(request: web.Request) -> web.Response:
        path = request.match_info.get("path", "")
        if not _safe(path):
            return web.Response(text="Invalid path", status=400)
        f = BASE / prefix / path
        if f.is_file():
            return web.FileResponse(f)
        return web.Response(text="File not found", status=404)
    return handler


def main() -> None:
    ap = argparse.ArgumentParser(description="Serve Small Architecture Exercise UI standalone")
    ap.add_argument("--host", default="127.0.0.1")
    ap.add_argument("--port", type=int, default=8188)
    args = ap.parse_args()

    app = web.Application()
    app.router.add_get("/pascal-editor", index)
    app.router.add_get("/pascal-editor/{path:.*}", editor_static)
    for p in ASSET_PREFIXES:
        app.router.add_get(f"/{p}/{{path:.*}}", _make_asset_handler(p))

    url = f"http://{'127.0.0.1' if args.host == '0.0.0.0' else args.host}:{args.port}/pascal-editor/"
    print(f"Small Architecture Exercise 独立网页版已启动: {url}")
    print("Ctrl+C 停止。")
    web.run_app(app, host=args.host, port=args.port, print=None)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        sys.exit(0)
