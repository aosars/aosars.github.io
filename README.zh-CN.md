<h1 align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/brand/aosar-dark.svg">
    <img src="assets/brand/aosar-color.svg" alt="AOSAR" width="420">
  </picture>
</h1>

<p align="center">Automotive Open Software Architecture（汽车开放软件架构）</p>

[English](README.md) · 简体中文

本仓库构建 AOSAR 文档门户，提供英文（`/`）和简体中文（`/zh/`）两个入口。
门户链接到 [Classic 文档][classic]和[主项目][project]，各项目独立发布自己的文档。

## 本地预览

在仓库根目录使用 Python 3.10 或更高版本执行以下命令，无需安装第三方包。

```sh
python tools/build.py --preview
python tools/check.py --preview
python -m http.server 8000 --bind 127.0.0.1 --directory _site
```

打开[英文首页](http://127.0.0.1:8000/)或[中文首页](http://127.0.0.1:8000/zh/)。
预览模式下，[Classic 文档][classic]链接指向 `docs.aosar.org`。编辑后请重新构建。
构建和检查命令应同时使用或同时省略 `--preview`。

## 维护门户

- 在 [tools/build.py](tools/build.py) 中同步维护中英文内容。
  搜索匹配门户收录的标题、说明和路径，不抓取项目文档正文。
- 在 [templates/index.html](templates/index.html) 中调整布局，
  在 [icons.svg](templates/icons.svg) 和 [stack.svg](templates/stack.svg)
  中维护图标和插图，在 [assets](assets/) 中维护样式和交互。
  [assets/brand](assets/brand/) 下的标识副本应与[品牌指南][brand]保持同步，
  并随附[上游许可证](assets/brand/LICENSE.txt)。品牌指南不授予额外的商标使用权。
- 页眉使用 GitHub 官方黑白两版 Invertocat 图标链接到组织主页。
  请随图标一并保留[来源与使用说明][marks]。
- 生产构建运行 `python tools/build.py` 和 `python tools/check.py`。
  离线检查会核对语言切换按钮、卡片标题、主题链接、搜索词，以及页面对脚本、样式表、
  站点图标和深浅色 AOSAR 标识的引用，并逐一比对 `ASSETS` 中的文件和源文件。
  [许可证](assets/brand/LICENSE.txt)和 [GitHub 声明][marks]虽未在页面中直接引用，
  也必须保留在 `ASSETS` 中。检查器会单独核对这两项。
  新增链接请另行访问目标站点核对。不要提交 `_site/`。
- 可选用 `ruff format tools` 格式化 Python 脚本。
  [pyproject.toml](pyproject.toml) 沿用主仓库的 100 字符行宽。

## 发布

在本仓库的 **Settings → Pages → Source** 中选择 **GitHub Actions**。
PR 只构建和检查，推送到 `main` 时自动部署。部署任务串行执行，
[`queue: max`][queue] 允许多个任务等待，防止迟到的旧构建挤掉排队中的新版。
轮到部署时，任务会核对 `main` 的最新提交，跳过过期构建。
需要重试时，在 `main` 分支手动发起一次新的
[Pages](.github/workflows/pages.yml) 运行。只有部署任务获得 Pages 写入和 OIDC 权限。
工作流使用的 Action 见[依赖登记表](dependencies/registry.csv)。

本地 `actionlint` 1.7.12 会将 `queue` 报为未知字段。GitHub Actions 已支持该字段，
删除它会使部署队列只能保留一个等待任务。

门户使用 [docs.aosar.org](https://docs.aosar.org/)，在组织站点的 Pages 设置中管理该域名。
Cloudflare 的 CNAME 记录将 `docs` 指向 `aosars.github.io`。无需提交 CNAME 文件。

Classic 沿用 `/aosar-classic/` 和 `/aosar-classic/zh/`，不单独绑定域名。
发布后检查中英文入口、[覆盖率报告][coverage]和项目页面的规范网址。
硬件文档发布后再添加其入口。

[queue]: https://docs.github.com/en/actions/how-tos/write-workflows/choose-when-workflows-run/control-workflow-concurrency
[coverage]: https://docs.aosar.org/aosar-classic/coverage/
[marks]: assets/github/NOTICE.txt
[classic]: https://docs.aosar.org/aosar-classic/zh/
[project]: https://github.com/aosars/aosar/blob/main/README.zh-CN.md
[brand]: https://github.com/aosars/aosar/blob/main/brand/README.zh-CN.md
