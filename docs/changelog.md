# Changelog

Top-level rolling index. **One entry per release**, newest first. Each release has a per-release diff doc under [`per-release/`](per-release/) that lists the exact added / removed / changed files vs the previous release.

For machine-readable diffs, compare the manifests in [`../manifests/`](../manifests/):

```bash
git diff alpha75..alpha90 -- manifests/
```

## Release index

> The same list comes from `git tag --merged main --sort=v:refname`. (The GitHub Pages changelog is hand-maintained; see *Updating the GitHub Pages site* in [`release-process.md`](release-process.md).) To regenerate this index:
>
> ```bash
> py -3 -c "import subprocess; t=subprocess.run(['git','tag','--merged','main','--sort=v:refname'],capture_output=True,text=True).stdout.split(); [print(f'- [{x}](per-release/{x}.md)') for x in reversed(t)]"
> ```

### Main line

The full list lives at [`per-release/`](per-release/). Open any specific release's diff:

- Latest: see [`per-release/beta2.1.md`](per-release/beta2.1.md) (patch over beta2: a new RAX that works beside OblivionPerfFix and stops a crash at spawn points that other mods tagged)
- Before that: see [`per-release/beta2.md`](per-release/beta2.md) (bug fixes for beta1, names and icons for OOO's special effects)
- Before that: see [`per-release/beta1.1.md`](per-release/beta1.1.md) (the game files of beta1; the test mods are a separate download)
- Before that: see [`per-release/beta1.md`](per-release/beta1.md) (the first beta)
- Previous: see [`per-release/alpha93.md`](per-release/alpha93.md)
- Before that: see [`per-release/alpha92.1.md`](per-release/alpha92.1.md) (patch over alpha92: two minor visual fixes, delta-only archive)
- And: see [`per-release/alpha92.md`](per-release/alpha92.md)
- … and so on, back to [`per-release/alpha00-premerge.md`](per-release/alpha00-premerge.md)

### Variants

- [`per-release/alpha32nex.md`](per-release/alpha32nex.md) — parallel Nexus-prep variant of `alpha32`. Lives on the `variants/alpha32nex` git branch.

## How releases are named

| Pattern | Example | Meaning |
|---------|---------|---------|
| `alphaNN` | `alpha37` | Main-line alpha. One per source folder `..._alphaNN`. |
| `alphaNN.M` | `alpha92.1` | Patch release over `alphaNN`. Its `.7z` holds only the files changed since the previous tag; see *Patch releases* in [`release-process.md`](release-process.md). |
| `betaN` | `beta2` | Main-line beta, a full install. |
| `beta1.1` | `beta1.1` | A full install, not a patch: beta1 without the test mods in the main archive. |
| `alpha00-premerge` | `alpha00-premerge` | The pre-merge snapshot (multiple legacy ESPs side-by-side). Tagged from source folder `..._alpha00_preMerge`. |
| `alphaNNxxx` | `alpha32nex` | Variant of `alphaNN`. Lives on a `variants/<name>` branch off the parent tag. |

## How a release becomes a commit

Every release is one commit on `main` (or on `variants/<name>` for variants). Commit subject = the tag name. The commit body links to the per-release diff doc.

```
git log --oneline alpha85..alpha90
```

## Numbering gaps

Some alpha numbers are absent from the source folder set: alpha 55, 56, and 72. Those are missing source folders, not skipped releases — the repo simply has no record of them.
