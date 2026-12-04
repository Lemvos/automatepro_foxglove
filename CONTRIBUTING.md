<!-- markdownlint-disable MD040 -->
# Contributing

Lemvos Robotics maintains the extensions and layouts in this repository.
Report a bug or ask for a feature in an [issue](https://github.com/Lemvos/automatepro_foxglove/issues), naming the extension or layout, its version and your Foxglove version.
Pull requests that add or improve a layout are welcome; pull requests that change a `.foxe` are not accepted, because each one is built from Lemvos' own sources.
Never report a vulnerability in a public issue; see [SECURITY.md](SECURITY.md).

## Checks

CI runs these checks on every pull request and every push to `pre-release`; run the same ones from the repository root before a pull request:

| Check | Command | Version in CI | Configuration |
| --- | --- | --- | --- |
| Layouts and extensions | `python3 .github/scripts/check-artifacts.py` | Python 3.10 | - |
| YAML | `yamllint .` | 1.38.0 | `.yamllint` |
| Markdown | `docker run --rm -u "$(id -u):$(id -g)" -v "$PWD:/workdir" davidanson/markdownlint-cli2:v0.18.1 "**/*.md"` | 0.18.1 | `.markdownlint-cli2.yaml` |
| Workflows | `actionlint` | 1.7.7, with `shellcheck` | - |

The layouts and extensions check requires every file in `layout/` to be valid JSON, and every `.foxe` to hold `package.json` and `dist/extension.js` and no source code or source map.

A pull request merges only when the `all-green` check passes, which needs every check above to succeed and the pull request title to be a Conventional Commits subject, such as `feat: add a GNSS layout`.
Pull requests are squash-merged, so the title becomes the commit on `pre-release`.

## Licensing of Contributions

Any contribution that you make to this repository will
be under the Apache 2 License, as dictated by that
[license](http://www.apache.org/licenses/LICENSE-2.0.html):

~~~
5. Submission of Contributions. Unless You explicitly state otherwise,
   any Contribution intentionally submitted for inclusion in the Work
   by You to the Licensor shall be under the terms and conditions of
   this License, without any additional terms or conditions.
   Notwithstanding the above, nothing herein shall supersede or modify
   the terms of any separate license agreement you may have executed
   with Licensor regarding such Contributions.
~~~
