# Notion Tasks for Omalauncher

A home-screen widget for Android that brings tasks from multiple Notion databases into one list. Tap the title to choose sources, filter by due date or property, sort, group, and adjust the layout.

## Install

Download the widget and checksum from the [latest release](https://github.com/fogrew/omalauncher-notion-tasks/releases/latest). Run `sha256sum -c SHA256SUMS` in the download directory to verify the file. Install Python and copy the widget to `~/.config/omalauncher/widgets/`.

### Install from source

Use [Omalauncher](https://github.com/SimonSchubert/omalauncher) with OWL 21 or later and its Arch Linux environment. Run these commands in the launcher terminal for a new installation.

```sh
pacman -S --needed git python
git clone https://github.com/fogrew/omalauncher-notion-tasks.git
cd omalauncher-notion-tasks
cp -i 25-notion-tasks.owl ~/.config/omalauncher/widgets/
owl-check ~/.config/omalauncher/widgets/25-notion-tasks.owl
```

If you already have a widget with that filename, back it up before replacing it.

## Connect Notion

Tap **Connect Notion** and enter a Notion personal access token in the widget. Grant access only to the databases you want to use. The widget discovers data sources named exactly **Tasks** or **Задачи** and queries up to four sources. When it recognizes an assignee field, it filters tasks by the connected user. Available controls depend on your database properties.

Creating, completing or trashing tasks and saving shared view changes can modify Notion data. These actions require write access.

## Voice controls

Tap the title, tap the microphone, speak, then tap **Stop**. Review the proposed changes before tapping **Apply**. You can also type a request.

- “Show overdue tasks from the first database, grouped by project”
- “Tomorrow, large text, hide times”
- “Покажи просроченные из первой базы, сгруппируй по проектам”

Android handles speech recognition. A local Python script matches English and Russian phrases. **Ask agent** explicitly forwards the request to your configured launcher agent.

## Privacy

The widget uses OWL secret storage for the token and contacts the Notion API directly. Keep tokens, launcher state and live previews out of version control.

## Releases

The widget file is the source of truth. Its `meta.version` uses three numbers. Increment the patch number for fixes, the minor number for compatible features, and the major number for incompatible changes. The separate `meta.owl` number specifies the minimum OWL language level.

### Publish on GitHub

Keep user-facing changes under **Unreleased** in the [changelog](CHANGELOG.md). Use Added, Changed, Deprecated, Removed, Fixed or Security as appropriate.

1. Update the version in the widget. Move the changes under a dated heading such as `## [1.0.1] - 2026-12-26`, keeping Unreleased at the top. Update the comparison links at the bottom.
2. Run `python3 scripts/release_notes.py v1.0.1` with the actual version. Review the output and commit the widget and changelog.
3. Push the commit to main, then create and push the matching tag with `git tag v1.0.1` and `git push origin v1.0.1`. Never reuse a published version.

GitHub Actions checks that the stable tag matches the widget and newest changelog entry, then publishes that entry as release notes with the widget and its SHA-256 checksum. Prerelease tags are unsupported.

### Update the widget store

For each update, copy the public file to `widgets/fogrew/notion-tasks/widget.owl` in a fork of [the widget store](https://github.com/SimonSchubert/omarchy-widgets). Run the store review command from that checkout and describe changes, including any new commands or packages, in a pull request.

```sh
java -jar tools/owl.jar review . widgets/fogrew/notion-tasks/widget.owl
```

The store publishes its catalog after merge. A GitHub release in this repository does not update the store. Use synthetic data for screenshots to keep task titles and workspace names private.

## License

[MIT](LICENSE)
