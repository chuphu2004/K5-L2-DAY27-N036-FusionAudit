"""Bật/tắt nền tối cho CVAT local, an toàn với extension Chill.

  python scripts/cvat_dark.py on|off [--container cvat_ui]

Lấy từ `cvat_view.py dark` (Day 25). Bản cũ đảo lại màu bằng `canvas{filter:...}`, nhưng Chill gán
`canvas.style.filter = brightness(...)` lên canvas point cloud: style inline đè CSS, canvas mất bước
đảo lại nên point cloud bị đảo màu. Bản này đảo lại ở thẻ cha của canvas, để filter của canvas
trống cho Chill.
"""
import argparse
import subprocess

DARK_CSS = ('<style id="cvat-dark">html{filter:invert(.9) hue-rotate(180deg);background:#111}'
            'img,video,[style*="background-image"],'
            # đảo lại ở thẻ cha gần nhất của canvas (không lồng hai lần), canvas để Chill dùng filter
            ':has(> canvas):not(:has(> canvas) *){filter:invert(1) hue-rotate(180deg)}</style>')
PATH = "/usr/share/nginx/html/index.html"


def main():
    p = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    p.add_argument("state", choices=["on", "off"])
    p.add_argument("--container", default="cvat_ui")
    args = p.parse_args()
    html = subprocess.run(["docker", "exec", args.container, "cat", PATH], check=True,
                          capture_output=True, text=True).stdout
    start = html.find('<style id="cvat-dark">')
    if start >= 0:
        html = html[:start] + html[html.index("</style>", start) + len("</style>"):]
    if args.state == "on":
        html = html.replace("</head>", DARK_CSS + "</head>", 1)
    subprocess.run(["docker", "exec", "-i", "-u", "root", args.container, "sh", "-c", f"cat > {PATH}"],
                   input=html, check=True, text=True)
    print(f"Nền tối: {args.state}. Tải lại trang CVAT (Ctrl+Shift+R).")


if __name__ == "__main__":
    main()
