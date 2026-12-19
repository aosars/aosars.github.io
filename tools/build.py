"""Build the two portal pages using only the Python standard library."""

from argparse import ArgumentParser
from html import escape
from pathlib import Path
from shutil import copyfile
from string import Template

ROOT = Path(__file__).resolve().parents[1]
TEMPLATES = ROOT / "templates"
SITE = ROOT / "_site"
GITHUB = "https://github.com/aosars"
CLASSIC = "/aosar-classic/"
PREVIEW_ORIGIN = "https://docs.aosar.org"

# Ship the notices alongside the assets referenced by the portal.
ASSETS = (
    "site.js",
    "site.css",
    "brand/aosar-color.svg",
    "brand/aosar-dark.svg",
    "brand/aosar-mark-color.svg",
    "brand/aosar-mark-white.svg",
    "brand/LICENSE.txt",
    "github/GitHub_Invertocat_Black.svg",
    "github/GitHub_Invertocat_White.svg",
    "github/NOTICE.txt",
)

# Keep the page and the search index in sync. Each row has one destination
# and two titles. Project paths use the repository's GitHub Pages prefix.
CARDS = [
    (
        "rocket",
        "",
        "Getting started",
        "快速开始",
        "Build AOSAR Classic and run the CAN example on Windows or Linux.",
        "在 Windows 或 Linux 上构建 AOSAR Classic，运行 CAN 主机示例。",
    ),
    (
        "layers",
        "docs/architecture/",
        "Architecture",
        "系统架构",
        "Explore the basic software layers and trace a signal through the CAN stack.",
        "了解基础软件各层的职责，追踪信号在 CAN 协议栈中的传递路径。",
    ),
    (
        "sliders",
        "config/",
        "ECU configuration",
        "ECU 配置",
        "Compare ECU profiles, configure routes, and validate your configuration.",
        "对比不同的 ECU 配置方案，设置通信路由并验证配置。",
    ),
]
REFERENCE = [
    ("chip", "bsw/", "BSW modules", "BSW 模块"),
    ("swap", "docs/rx-contract/", "CAN reception", "CAN 接收契约"),
    ("send", "docs/tx-contract/", "CAN transmission", "CAN 发送契约"),
    ("check", "docs/bsw-requirements/", "Requirements matrix", "需求覆盖矩阵"),
]
PROJECT = [
    ("map", "ROADMAP", "Project roadmap", "项目路线图"),
    ("users", "CONTRIBUTING", "Contributing", "贡献指南"),
    ("box", "dependencies/README", "Third-party dependencies", "第三方依赖"),
    ("pen", "brand/README", "Brand assets", "品牌素材"),
]
MORE = [
    ("docs/foundation-types/", "Foundation types", "基础类型"),
    ("docs/host-runtime/", "Host runtime", "主机运行环境"),
    ("adapters/", "Integration adapters", "集成适配器"),
    ("docs/bsw-configuration/", "BSW configuration and build", "BSW 配置与构建"),
    ("docs/com-groups/", "I-PDU groups", "I-PDU 分组"),
    ("docs/com-tx-timing/", "Com transmit timing", "Com 发送时序"),
    ("docs/com-explicit-send/", "Explicit I-PDU send", "I-PDU 主动发送"),
    ("docs/com-metadata/", "Com metadata", "Com 元数据"),
    ("docs/cansm/", "CAN state manager (CanSM)", "CAN 状态管理器（CanSM）"),
    ("docs/network-management/", "Network management", "网络管理"),
    ("docs/misra-baseline/", "MISRA baseline", "MISRA 阶段基线"),
    ("docs/c-coding-standard/", "C coding standard", "C 编码规范"),
    ("docs/c-comment-standard/", "Comment standard", "注释规范"),
    ("docs/third-party/", "Third-party notices", "第三方声明"),
    ("CHANGELOG/", "Classic changelog", "Classic 更新日志"),
    ("SECURITY/", "Classic security policy", "Classic 安全策略"),
]


COVERAGE = ("Coverage report", "覆盖率报告")


def topic_attrs(href, en, cn):
    return f'href="{escape(href)}" data-search="{escape(en)} {escape(cn)}"'


def icon(name):
    return f'<svg class="icon" aria-hidden="true"><use href="#i-{name}"/></svg>'


def render(zh, preview):
    def tr(en, cn):
        return escape(cn if zh else en)

    def project(path):
        return f"{GITHUB}/aosar/blob/main/{path}{'.zh-CN' if zh else ''}.md"

    base = (PREVIEW_ORIGIN if preview else "") + CLASSIC
    classic = base + ("zh/" if zh else "")
    cards, references, resources, topics = [], [], [], []
    for symbol, path, en, cn, summary, description in CARDS:
        cards.append(
            f'<a class="card" {topic_attrs(classic + path, en, cn)}>'
            f'<span class="tile">{icon(symbol)}</span>'
            f"<h3>{tr(en, cn)}</h3><p>{tr(summary, description)}</p>"
            f"{icon('arrow')}</a>"
        )
    for links, target, resolve, arrow in [
        (REFERENCE, references, lambda path: classic + path, "right"),
        (PROJECT, resources, project, "external"),
    ]:
        for symbol, path, en, cn in links:
            target.append(
                f"<a {topic_attrs(resolve(path), en, cn)}>"
                f"{icon(symbol)}{tr(en, cn)}{icon(arrow)}</a>"
            )
    for path, en, cn in MORE:
        topics.append(f"<a {topic_attrs(classic + path, en, cn)}>{tr(en, cn)}</a>")
    topics.append(f"<a {topic_attrs(base + 'coverage/', *COVERAGE)}>{tr(*COVERAGE)}</a>")

    def source(file):
        return (TEMPLATES / file).read_text(encoding="utf-8")

    result = Template(source("index.html")).substitute(
        lang=tr("en", "zh-CN"),
        title=tr("AOSAR Docs", "AOSAR 文档"),
        docs=tr("Docs", "文档"),
        current=tr("/", "/zh/"),
        other=tr("/zh/", "/"),
        other_lang=tr("zh-CN", "en"),
        language=tr("简体中文", "English"),
        skip=tr("Skip to content", "跳到正文"),
        nav=tr("Main navigation", "主导航"),
        roadmap=tr("Roadmap", "路线图"),
        roadmap_url=project("ROADMAP"),
        contribute=tr("Contribute", "参与贡献"),
        contribute_url=project("CONTRIBUTING"),
        theme=tr("Dark mode", "深色模式"),
        icons=source("icons.svg"),
        art=source("stack.svg"),
        intro=tr(
            "Build, configure, and test automotive basic software with AOSAR Classic.",
            "从主机示例开始，学习如何构建、配置和测试 AOSAR Classic 汽车基础软件。",
        ),
        search=tr("Search documentation", "搜索文档"),
        close=tr("Close", "关闭"),
        empty=tr("No matches. Try CAN, ECU, or BSW.", "没有找到匹配的文档。试试 CAN、ECU 或 BSW。"),
        browse=tr("Browse documentation", "浏览文档"),
        cards="\n".join(cards),
        reference=tr("Classic reference", "Classic 参考手册"),
        links="\n".join(references),
        project=tr("Project resources", "项目资源"),
        resources="\n".join(resources),
        more=tr("More Classic topics", "更多 Classic 主题"),
        topics="\n".join(topics),
        source=tr("Portal source", "门户源码"),
    )
    output = SITE / "zh" if zh else SITE
    output.mkdir(parents=True, exist_ok=True)
    (output / "index.html").write_text(result, encoding="utf-8", newline="\n")


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--preview", action="store_true", help="Open Classic on the live site")
    args = parser.parse_args()
    for asset in ASSETS:
        destination = SITE / "assets" / asset
        destination.parent.mkdir(parents=True, exist_ok=True)
        copyfile(ROOT / "assets" / asset, destination)
    for chinese in (False, True):
        render(chinese, args.preview)
