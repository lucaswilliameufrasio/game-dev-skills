# Optional local automation

Run from the skills checkout with Python 3.11+ (on Windows use `py -3.11` or your installed Python 3 command). No downloads, dependency install, project launch, or network calls occur. Inputs are local; outputs go to stdout except for explicitly archiving a screenshot. Keep output artifacts outside shipped assets. Use scripts only on a checkout you are authorized to inspect; do not share the outputs before reviewing them.

| Command (`python3 scripts/game_tools.py …`) | Input and output |
|---|---|
| `detect /path/to/game` | Engine candidates with source path and declared/locked version signals. Confirm installed executables and supported APIs separately. |
| `dependencies /path/to/game` | Project manifest and lockfile locations; JS package-manager, engine and dependency declarations. Use native project tools for resolved graphs (e.g. `cargo tree --locked --offline` if cached). |
| `inventory /path/to/game` | Common art/audio/font sources and exports, by project-relative path, bytes and format. Build/vendor directories and symlinks are skipped. |
| `licenses path/to/ASSET_MANIFEST.json --commercial` | Manifest consistency, unique IDs, source provenance, permission flags and recorded adaptations. Use `project-original` only for original assets with rights recorded. Review source terms and shipped-file coverage separately. |
| `asset-budgets /path/to/game --max-texture-edge 2048 --max-triangles 100000` | Per-asset PNG/KTX2 max edge and glTF/GLB triangle counts across mesh definitions (not per-scene instances). Unsupported texture/model formats in the inventory get `not tested`; use an engine/importer check. Pick project limits rather than copying illustrative numbers. |
| `screenshot screenshot.png /path/to/evidence run-01 lobby` | Archive an already captured image using its content hash; repeats reuse the same path. The destination filesystem must support hard links (e.g. NTFS/APFS/ext4). This does not validate image contents or visual quality. |
| `performance budgets.json measurements.json` | Compare canonical unit/statistic/tier/scenario observations to non-negative max limits, including missing observations. This does not collect measurements. |
| `report results.json` | Emit a Markdown gate report; omitted gates show `not tested`. Verified rows require scenario reproduction and evidence pointers; still inspect the actual evidence. |

All tools exit `2` on invalid inputs. The budget commands exit `1` on any threshold failure, `3` on missing/unsupported coverage without a threshold failure, and `0` when checked rows pass. `report` exits `0` on successful formatting even if a gate failed. Check every applicable required gate before release.

Budget array example:

```json
[{"tier":"baseline-web","scenario":"full-wave","metric":"frame-time","statistic":"p95","unit":"ms","max":16.67}]
```

Measurements shape (empty here because no run was performed; real rows use the same identity keys plus `value`):

```json
{"build":"replace-with-build-ID","evidence":"replace-with-trace-path","measurements":[]}
```

Quality report input example (add `expected`, `observed`, `repro` and `evidence` on verified rows):

```json
{"build":"candidate","context":"baseline browser / fixed seed","results":[{"gate":"input","required":true,"status":"not tested","reason":"Headed pointer-lock run pending."}]}
```

Use `python3 scripts/validate_skills.py` for this collection's strict, single-line frontmatter convention, resource links and fixture routing. An already installed `skills-ref` can additionally validate standard Agent Skills syntax (`skills-ref validate skills/game-browser-development`). The local unittest suite runs synthetic files and does not assert game quality or model activation.
