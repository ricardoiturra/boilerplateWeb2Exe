import os
import sys

import webview


def resource_path(relative_path: str) -> str:
    try:
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.abspath(".")
    return os.path.join(base_path, relative_path)


if __name__ == "__main__":
    html_path = resource_path(os.path.join("front", "index.html"))
    webview.create_window(
        "Boilerplate Web2Exe",
        html_path,
        width=1000,
        height=700,
        min_size=(800, 560),
    )
    webview.start(debug=False)
