"""
LP高速量産サーバー
使い方:
  python lp/app.py
  → http://localhost:5001/lp/supplement でプレビュー

新しいLP追加手順:
  1. lp/configs/ に新しい設定ファイルを作成（sample_supplement.py をコピー）
  2. LP_ROUTES に追加するだけ
"""

import os
import sys
import importlib
from flask import Flask, render_template
from jinja2 import Environment, FileSystemLoader

app = Flask(__name__)
app.template_folder = os.path.join(os.path.dirname(__file__), "templates")

# ─── LP ルーティング設定 ────────────────────────────────────────────
# slug → configモジュール名  (configs/xxx.py の xxx 部分)
LP_ROUTES = {
    "supplement": "sample_supplement",
    "job_agent":  "job_agent",
    # "英語教材":   "english_course",   ← こんな感じで追加するだけ
    # "投資セミナー": "invest_seminar",
}

def load_config(module_name: str) -> dict:
    """configs/xxx.py の CONFIG dict を動的にロードする"""
    spec_path = os.path.join(os.path.dirname(__file__), "configs", f"{module_name}.py")
    spec = importlib.util.spec_from_file_location(module_name, spec_path)
    mod  = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.CONFIG

@app.route("/lp/<slug>")
def render_lp(slug: str):
    module_name = LP_ROUTES.get(slug)
    if not module_name:
        return f"LP '{slug}' not found. Available: {list(LP_ROUTES.keys())}", 404
    config = load_config(module_name)
    return render_template("lp_base.html", config=config)

@app.route("/lp/")
def lp_index():
    links = "".join(f'<li><a href="/lp/{s}">/lp/{s}</a></li>' for s in LP_ROUTES)
    return f"<h2>LP一覧</h2><ul>{links}</ul>"

if __name__ == "__main__":
    port = int(os.environ.get("LP_PORT", 5001))
    print(f"\n✓ LP サーバー起動: http://localhost:{port}/lp/\n")
    app.run(host="0.0.0.0", port=port, debug=True)
