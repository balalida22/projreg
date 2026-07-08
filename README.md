# projreg

`projreg` is a local CLI register for a folder full of projects. It creates or clones project directories, keeps structured metadata about each project, and generates a `projects.md` file for reading and sharing.

The CLI name is **projreg**: short for project register.

## Register Rules

- The project house is one directory that contains all registered project folders.
- Config lives at `~/.config/projreg/config.json` by default. If `XDG_CONFIG_HOME` is set, it uses `$XDG_CONFIG_HOME/projreg/config.json`.
- Canonical project data lives at `<project-house>/.projreg/projects.json`.
- The human-readable register is generated at `<project-house>/projects.md`.
- `projects.md` is generated output. Use `projreg set`, `projreg finish`, or `projreg prompt` to edit metadata.
- Project names must be unique and must be direct child folder names under the project house.
- Remote Git URLs must be unique when recorded. `git@github.com:user/repo.git` and `https://github.com/user/repo.git` are treated as the same repo.
- Dates are stored as `YYYY-MM-DD`. The CLI also accepts `YYYYMMDD` and `today`.
- Build mode is one of `hand-written`, `ai-vibed`, `hybrid`, or `unknown`.
- `ai-vibed` and `hybrid` projects must record at least one prompt.

If `projreg` first writes a generated `projects.md` over an existing hand-written file, it saves the old file as `projects.md.legacy`.

## Install

From this repository:

```bash
python3 -m pip install --user -e .
```

If `~/.local/bin` is not on your `PATH`, add it:

```bash
export PATH="$HOME/.local/bin:$PATH"
```

You can also use `pipx`:

```bash
pipx install .
```

Verify:

```bash
projreg --version
```

## First-Time Setup

Initialize the register for your project house:

```bash
projreg init --project-home ~/projects
```

Show the saved config:

```bash
projreg config --show
```

Change the default project house later:

```bash
projreg config --project-home ~/work
```

Use a different project house for one command:

```bash
projreg --home ~/experiments list
```

## Create a New Project

Create a folder under the project house, run `git init`, register it, and regenerate `projects.md`:

```bash
projreg new focus-search \
  --what "Searches videos from YouTube and Bilibili." \
  --how "Uses platform APIs, local caching, and terminal formatting." \
  --build hand-written
```

## Clone and Register a GitHub Project

Clone into the project house and register the remote:

```bash
projreg clone git@github.com:balalida22/focus-search.git
```

Override the folder name:

```bash
projreg clone git@github.com:balalida22/focus-search.git focus-search-v2
```

Before cloning, `projreg` checks whether the folder name is already registered and whether the remote is already registered under another name.

## Register an Existing Folder

The folder must already be a direct child of the project house:

```bash
projreg add ~/projects/focus-search \
  --what "Searches videos from YouTube and Bilibili." \
  --how "Uses API calls, JSON processing, cache files, and terminal output." \
  --build hand-written
```

If the folder is a Git repo, `projreg` records `remote.origin.url` when present.

## Update Metadata

Set or replace project metadata at any time:

```bash
projreg set focus-search \
  --start-date 2026-02-25 \
  --what "Terminal search for YouTube and Bilibili videos." \
  --how "Calls provider APIs, caches responses, filters results, and formats terminal output." \
  --build hybrid
```

Append an AI build prompt:

```bash
projreg prompt focus-search --text "Build a terminal video search CLI with caching and filters."
```

Read a prompt from a file:

```bash
projreg prompt focus-search --file prompt.txt
```

Mark a project finished:

```bash
projreg finish focus-search --end-date 2026-03-24
```

Clear fields when needed:

```bash
projreg set focus-search --clear-end-date
projreg set focus-search --clear-prompts
projreg set focus-search --clear-remote
```

## Inspect and Validate

List projects:

```bash
projreg list
```

Show one project:

```bash
projreg show focus-search
```

Regenerate `projects.md`:

```bash
projreg render
```

Check register consistency:

```bash
projreg doctor
```

`doctor` reports duplicate names, duplicate remotes, invalid dates, missing finish dates, and missing prompts for AI-built projects. It also warns when useful metadata such as "what it does" or "how it is implemented" has not been recorded yet.
