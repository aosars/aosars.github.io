<h1 align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/brand/aosar-dark.svg">
    <img src="assets/brand/aosar-color.svg" alt="AOSAR" width="420">
  </picture>
</h1>

<p align="center">Automotive Open Software Architecture</p>

English · [简体中文](README.zh-CN.md)

This repository builds the AOSAR documentation portal in English (`/`)
and Simplified Chinese (`/zh/`). It links to [Classic][classic] and the
[main project][project]. Each project publishes its own documentation.

## Preview

Use Python 3.10 or newer in the repository root. No packages are required.

```sh
python tools/build.py --preview
python tools/check.py --preview
python -m http.server 8000 --bind 127.0.0.1 --directory _site
```

Open [English](http://127.0.0.1:8000/) or [中文](http://127.0.0.1:8000/zh/).
Preview links open [Classic][classic] on `docs.aosar.org`. Rebuild after
editing. Use `--preview` on both commands or omit it on both.

## Editing the portal

- Update both languages in [tools/build.py](tools/build.py). Search matches
  portal titles, descriptions and paths. It does not fetch project content.
- Edit [templates/index.html](templates/index.html) for layout,
  [icons.svg](templates/icons.svg) and [stack.svg](templates/stack.svg) for
  artwork, and [assets](assets/) for styles and behavior.
  Keep the logo copies in [assets/brand](assets/brand/) in sync with the
  [brand guide][brand]. The [upstream license](assets/brand/LICENSE.txt)
  accompanies these copies. The guide grants no extra trademark rights.
- The header links to the GitHub organization using the original black and
  white Invertocat marks. Keep the [source and usage note][marks] with them.
- Run `python tools/build.py` and `python tools/check.py` for production.
  The offline check verifies the language switch, card titles, topic URLs,
  search terms and HTML references to the script, stylesheet, favicon and
  both AOSAR logos. It compares each file in `ASSETS` with its source.
  Keep [the license](assets/brand/LICENSE.txt) and [the GitHub notice][marks]
  in `ASSETS` even though the pages do not link to them. The check requires
  both entries independently. Verify new links on the target site separately.
  Do not commit `_site/`.
- Optionally run `ruff format tools` to format the Python scripts. The shared
  100-character line length is set in [pyproject.toml](pyproject.toml).

## Publishing

Select **Settings → Pages → Source → GitHub Actions** for this repository.
Pull requests only build and check. Pushes to `main` deploy automatically.
Deployments run one at a time. [`queue: max`][queue] lets multiple builds
wait so a late build cannot displace a newer one. Once a job reaches the
front of the queue, it checks the current `main` commit and skips outdated
builds. To retry, start a new run of
[Pages](.github/workflows/pages.yml) on `main`.
Only the deploy job receives Pages write and OIDC permissions.
CI actions are listed in the [dependency register](dependencies/registry.csv).

Local `actionlint` 1.7.12 reports `queue` as an unknown key. GitHub Actions
supports it. Removing the key would leave only one pending deployment.

The organization site uses [docs.aosar.org](https://docs.aosar.org/).
Manage this domain in the organization site's Pages settings. The Cloudflare
CNAME points `docs` to `aosars.github.io`. No CNAME file is needed.

Keep Classic at `/aosar-classic/` and `/aosar-classic/zh/` with no separate
custom domain. Check both languages, the [coverage report][coverage] and
project canonical URLs after publishing. Add hardware links when its
documentation is published.

[queue]: https://docs.github.com/en/actions/how-tos/write-workflows/choose-when-workflows-run/control-workflow-concurrency
[coverage]: https://docs.aosar.org/aosar-classic/coverage/
[marks]: assets/github/NOTICE.txt
[classic]: https://docs.aosar.org/aosar-classic/
[project]: https://github.com/aosars/aosar
[brand]: https://github.com/aosars/aosar/blob/main/brand/README.md
