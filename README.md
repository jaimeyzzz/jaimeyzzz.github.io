# 个人主页与博客

## 内容入口

| 任务 | 文件位置 |
| --- | --- |
| 修改主页和论文信息 | `index.md`、`_data/publications.yml` |
| 撰写草稿 | `_drafts/slug.md`，预览器只扫描这一层，用文章头部的 `topic` 分组 |
| 管理论文阅读计划 | `.agent-workflow.json`，阅读笔记写入对应草稿 |
| 维护博客目录和已发布文章 | `blog/index.html`、`_posts/YYYY-MM-DD-slug.md` |
| 修改布局和样式 | `_layouts/`、`_includes/`、`_sass/`、`assets/css/` |
| 管理公开资源 | `assets/`，其中 `assets/zhihu/` 的图片供知乎按公开地址抓取 |

## 工具

在项目根目录执行 `python3 -m pip install -r tools/requirements.txt` 安装 Python 依赖。站点构建和平台导出还需要 Jekyll。

| 用途 | 命令 |
| --- | --- |
| 实时预览 | `python3 tools/preview/server.py`，打开 <http://127.0.0.1:8811/> |
| 静态预览 | `python3 tools/preview/render.py`，打开 `.preview/blog/index.html` |
| 微信本地预览 | `python3 tools/publish/wechat_sync.py` |
| 知乎复制页 | `python3 tools/publish/zhihu_export.py` |
| 构建后检查 | `python3 tools/ci/validate_site_build.py` |

平台参数见[导出说明](tools/publish/README.md)。GitHub Actions 在 [工作流目录](.github/workflows/) 调用 `tools/ci/` 下的站点检查和讨论同步脚本。

## 本地文件与归档

- `.preview/` 按用途分为 `blog/`、`wechat/`、`zhihu/` 和 `checks/`，旧文章预览保存在 `blog/archive/`。
- `_site/` 和 `.jekyll-cache/` 由 Jekyll 生成。请直接编辑源文件。
- `_archive/original-theme/` 保存原始示例模板，已从站点构建中排除。
- `_drafts/` 保存未发布文章，`research/notes/` 可存放尚未整理成文章的研究材料。WebApp 的独立实验目录由应用在项目旁的 `../homepage.experiments/` 管理，保留其原有目录名和实验标识。
- 草稿、研究材料、`.agent-workflow.json`、`reading-plan.json`、`.secrets/` 和预览均不提交到公开仓库。私有写作资料需要单独备份。Git 不保存空目录，首次使用时可创建 `research/notes/`。
- 发布前运行 `python3 tools/ci/validate_site_build.py` 检查已构建的站点。不要使用 `jekyll build --drafts` 生成发布目录。
