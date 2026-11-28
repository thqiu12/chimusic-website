# 知日音乐 CHIMUSIC 官网

纯静态站，中文版在 `/`，日文版在 `/ja/`。

```bash
python3 build.py                                # 构建到 _site/
python3 -m http.server 4388 --directory _site   # 本地预览 http://localhost:4388
SITE_URL=https://域名 python3 build.py           # 上线构建（写 canonical / hreflang / sitemap）
NOINDEX=1 python3 build.py                      # 预览环境，禁止收录
```

- `pages.py`：全部页面内容，中日文案成对写在 `L("中文", "日本語")` 里；数字集中在文件开头。
- `build.py`：页面骨架、页头页脚、结构化数据、sitemap，以及构建后的检查（中日页面成对、站内链接有效、每页一个 h1）。
- `static/`：样式、字体、照片。
- `docs/design.md`：设计说明、内容来源和口径。

- 正式网址 https://www.chinichi.com/music/ ，上传方法见 `上线步骤.md`（`./pack.sh` 打包）。
- 确认用网址 https://thqiu12.github.io/chimusic-website/ （推到 main 自动更新，禁止收录）。

上线前按 `~/.claude/CLAUDE.md` 的规则跑手机版 Lighthouse。
