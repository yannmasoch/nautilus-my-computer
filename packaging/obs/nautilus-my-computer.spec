Name:           nautilus-my-computer
Version:        0.13.5
Release:        0
Summary:        My Computer for Nautilus, what GNOME Files should have always been

License:        MIT
URL:            https://github.com/yannmasoch/nautilus-my-computer
Source0:        %{url}/archive/refs/tags/v%{version}.tar.gz

BuildArch:      noarch
BuildRequires:  gettext-tools
BuildRequires:  make
BuildRequires:  python3

Requires:       python3-nautilus
Requires:       libadwaita

%description
My Computer is a custom view for GNOME Files (Nautilus), showing all your
drives, volumes, and network mounts with usage levels in one clean panel:
System, Devices and Drives, Removable Devices, and Network Volumes, with
usage bars, context menus, live refresh, and mount/unmount/eject actions.

%prep
%autosetup

%build
make build

%install
%make_install
%find_lang %{name}

%files -f %{name}.lang
%license LICENSE
%dir %{_datadir}/nautilus-python
%dir %{_datadir}/nautilus-python/extensions
%{_datadir}/nautilus-python/extensions/nautilus-my-computer.py
%{_datadir}/nautilus-python/extensions/nautilus_my_computer/
%dir %{_datadir}/glib-2.0
%dir %{_datadir}/glib-2.0/schemas
%{_datadir}/glib-2.0/schemas/io.github.yannmasoch.nautilus-my-computer.gschema.xml

%changelog
* Fri Dec 25 2026 Yann Masoch <231734284+yannmasoch@users.noreply.github.com> - 0.13.5-0
- Add Shift+Delete to permanently delete selected items in Column View
- Detect immutable systems and toolbox containers in the installer
- Add Japanese, Kazakh, Occitan, Swedish, and Vietnamese translations
- Show the native dashed icon border on cut items in Column View
- Label the Column View paste item "Paste Into Folder"
- Update Arabic, Catalan, Chinese (Simplified), Estonian, French, German, Interslavic, Korean, Polish, and Turkish translations
- Fix cut and paste in Column View
- Refresh Column View columns when a folder changes outside Column View
- Match native GTK trackpad scroll speed in Column View
- Fix unmounted volumes with the same name collapsing into one disk card
- Fix a startup crash caused by a stale settings schema
* Sun Nov 1 2026 Yann Masoch <231734284+yannmasoch@users.noreply.github.com> - 0.13.4-0
- Prompt for an administrator password when opening protected folders in Computer view and Column View
- Add a Hide action and hidden drives list for disk cards in the Computer view
- Add Empty Trash and Trash Settings to the Trash card menu
- Column View menu now mirrors Nautilus terminal items and respects xdg-terminal-exec
- Add code of conduct, security policy, and issue and pull request templates
- Publish the PPA to every Ubuntu series with per-series versions
- Fix Nautilus crashing when browsing or leaving a network location
- Disable Grid, List, and Column views in the Network view
- Fix a Computer view crash when scrolling or resizing, and let disk columns adapt natively
- Fix Weblate translation sync being blocked by merge conflicts
- Add Croatian, Serbian, Bosnian, Montenegrin, and Interslavic translations
- Update Polish and Russian translations
* Mon Oct 19 2026 Yann Masoch <231734284+yannmasoch@users.noreply.github.com> - 0.13.3-0
- Add Column View drag and drop (Ctrl to copy, hover a folder to open it)
- Add Column View multi-selection (Shift ranges, Ctrl toggle, Ctrl+A) that carries over to List/Grid
- Add Finder-style preview for multi-file selections in Column View
- Clicking empty space or a file in Column View now ends the path at that column
- Match Nautilus drop feedback in Column View, with a single-column blue highlight
- Fix the sidebar disappearing after repeated navigation or multiple windows
- Update translations
* Tue Aug 25 2026 Yann Masoch <231734284+yannmasoch@users.noreply.github.com> - 0.13.2-0
- Own the View Options popover, fixing Grid/List/Column/Computer sort menu inconsistencies
- Preferred Folders captions now follow Nautilus's native "Captions" setting
- Match native Nautilus hover, pressed, and selected states in Computer and Column views
- Add Column View keyboard navigation (arrows, Home/End, Page Up/Down, Return)
- Fix Column View needing three clicks to open a file on non-GNOME single-click setups (e.g. KDE)
- Fix Column View CPU spike and slow loading in large folders
- Fix Column View sort menu not applying the chosen sort
- Fix Nautilus opening many windows on startup on some versions
- Fix a developer-only debug helper that never actually navigated (no effect on normal use)
- Add Polish, Romanian, and Chinese (Simplified) translations
- Update German, Turkish, Estonian, Catalan, Spanish, and Hungarian translations

* Tue Aug 04 2026 Yann Masoch <231734284+yannmasoch@users.noreply.github.com> - 0.13.1-0
- Fix a critical bug where navigating to or away from Column View could pin a CPU core and freeze Nautilus
- Column View now respects the "Sort folders before files" preference
- Column View's Type sort now groups files by their actual type instead of sorting alphabetically
- Fix Column View sorting to order filenames the same way Nautilus does (numbered files, dotfiles)
- Column View's Size sort now puts folders before files, matching Nautilus
- Column View's time-based sorts now break ties consistently; fix the Accessed Time sort option
- Fix backup files not being hidden in Column View when "Show Hidden Files" is off
- Packaging publishing (AUR, COPR, PPA) now waits for the GitHub release to finish before running
- Many menu and panel labels now use the exact same wording as the rest of your desktop, translated in far more languages

* Sun Aug 02 2026 Yann Masoch <231734284+yannmasoch@users.noreply.github.com> - 0.13.0-0
- Remember the last-picked view (Grid, List, or Column) instead of always resetting to the file view
- Middle-click disk cards, Preferred Folder cards, and Column View rows to open a background tab; Ctrl+middle-click opens a new window
- Give the Computer view real per-tab state (selection, scroll, filter no longer shared across tabs)
- Fix the native Grid/List view button disappearing from the widget tree behind the switcher
- Fix noisy debug warnings printed to the terminal log when drawing the Computer view
- Fix a sidebar location click from the Computer view sometimes needing a second click to navigate away
- Fix the first disk/folder card auto-selecting on cold start and the sidebar highlight lagging behind the panel
- Add Estonian translation
- Update Portuguese (Brazil), German, Arabic, Catalan, Greek, Spanish, French, Hungarian, Italian, Korean, Portuguese, Russian, and Turkish translations

* Wed Jul 29 2026 Yann Masoch <231734284+yannmasoch@users.noreply.github.com> - 0.12.6-0
- Fix hidden (dot-prefixed) disks not respecting the Show Hidden Files setting
- Fix hidden disks not grouping together in Name/Type sort
- Bundle a proper Miller View icon fallback for icon themes missing their own (Adwaita, Yaru, Breeze)
- Fix Miller View icon not updating live on icon theme change
- Add Portuguese (Brazil) translation
- Update French, German, and Spanish translations
- Reorganize and clean up the README

* Sun Jul 26 2026 Yann Masoch <231734284+yannmasoch@users.noreply.github.com> - 0.12.5-0
- Publish to the AUR (Arch User Repository)
- Expand ~/ to the home directory in Preferred Folders paths
- Add Greek translation
- Update German translation
- Document extension availability (stillOS, AUR, and other package repos) in the README
- Move translation management to Weblate and automate .po/.pot syncing
- Start Nautilus on the Computer view by default
- Add Trash to the default Preferred Folders, ordered to match the Nautilus sidebar
- Fix the sidebar icon in Preferences breaking on Yaru and other icon themes

* Tue Jul 21 2026 Yann Masoch <231734284+yannmasoch@users.noreply.github.com> - 0.12.4-0
- Add card filtering in My Computer: type any letter to filter cards live
- Fix custom folder icons updating instantly instead of on a poll timer
- Fix Preferred Folders losing drop-position highlight during reorder
- Fix custom icons and default icons for Recent, Starred, and Network
- Fix Recent folder showing the wrong icon and re-pin corrupting its saved
  location
- Fix two bugs upstream in ChromaLeon so folder color tinting also applies
  to Recent, Starred, and Network icons

* Sun Jul 19 2026 Yann Masoch <231734284+yannmasoch@users.noreply.github.com> - 0.12.3-0
- Add captions to Preferred Folders, showing item count and last-modified
  date, toggleable from Settings
- Resize Preferred Folders and disk cards together with Nautilus's own
  zoom level, forwarding Ctrl+scroll to zoom the Computer view
- Split the Settings dialog into tabs by category
- Add a --help flag to the install script
- Fix Preferred Folders and disk cards to align to the same grid Nautilus
  uses, fixing sizing and padding mismatches
- Fix Preferred Folders not updating immediately on rename, delete, or move
- Fix custom folder icons not showing in the My Computer panel
- Fix home folders showing system language names instead of the real name
- Fix German (de_DE) translations not loading

* Mon Jul 13 2026 Yann Masoch <231734284+yannmasoch@users.noreply.github.com> - 0.12.2-0
- Fix the Column View switcher segment showing a broken icon on systems
  whose icon theme (including Adwaita itself) doesn't ship
  view-column-symbolic

* Mon Jul 13 2026 Yann Masoch <231734284+yannmasoch@users.noreply.github.com> - 0.12.1-0
- Replace the two-state view-mode button with a segmented Grid/List/Column
  switcher, so all three views are one click away

* Mon Jul 13 2026 Yann Masoch <231734284+yannmasoch@users.noreply.github.com> - 0.12.0-0
- Add an early, opt-in Column View (beta): browse folders as Miller-style
  columns alongside the normal file view and the Computer panel

* Wed Jul 08 2026 Yann Masoch <231734284+yannmasoch@users.noreply.github.com> - 0.11.9-0
- Fix the extension failing to load entirely on GNOME Files 47 and 48,
  where the Computer view never appeared and no error was visible outside
  a terminal (issue #61)
- Fix the Computer icon getting permanently stuck next to a tab's label
  after navigating that tab away from the Computer view (issue #29)
- Fix the address bar showing no icon for Computer (with a stray "/" in
  front of the name instead) on some systems, confirmed on Fedora 41

* Tue Jul 07 2026 Yann Masoch <231734284+yannmasoch@users.noreply.github.com> - 0.11.8-0
- Fix the install script failing with a GitHub rate-limit error (429) for
  users on shared or VPN networks, by downloading the extension as a single
  archive instead of many separate files. Also fix `bash install.sh` run
  from a manually cloned copy being incorrectly treated as an online
  install instead of installing from the local files.

* Tue Jul 07 2026 Yann Masoch <231734284+yannmasoch@users.noreply.github.com> - 0.11.7-0
- Fix a drive being listed twice in the Computer view when it is mounted
  through autofs (e.g. some fstab/NAS network share setups): the autofs
  trigger mount and the real filesystem mounted on top of it were both
  shown as separate cards. The scanner now only accepts known real-storage,
  network, or optical filesystem types, imports GIO's shadowed-mount
  signal, and collapses any leftover same-mountpoint duplicates to the
  visible mount (issue #57).

* Mon Jul 06 2026 Yann Masoch <231734284+yannmasoch@users.noreply.github.com> - 0.11.6-0
- Fix a permanently blank Computer view inside file-picker dialogs
  (NautilusFileChooser), and a multi-tab regression found while fixing it.
  Navigation detection now watches window/slot location instead of window
  title (issue #55).

* Mon Jul 06 2026 Yann Masoch <231734284+yannmasoch@users.noreply.github.com> - 0.11.5-0
- Add GNOME/Nautilus version-detection helpers and fix two GNOME 47
  compatibility issues: sidebar row resolves NautilusGtkSidebarRow (47)
  or NautilusSidebarRow (48+), and the Preferred Folders/disk-grid
  FlowBox now uses halign=FILL unconditionally.

* Mon Jul 06 2026 Yann Masoch <231734284+yannmasoch@users.noreply.github.com> - 0.11.4-0
- Fix OBS auto-rebuild: the workflow's rebuild_package step only
  re-triggers a build of already-committed sources, it never re-runs
  the _service, so every tag push kept rebuilding the same stale
  content. Switched to trigger_services, which re-runs the _service
  (re-fetching the spec and tarball from GitHub) and auto-triggers a
  rebuild once the content changes.

* Mon Jul 06 2026 Yann Masoch <231734284+yannmasoch@users.noreply.github.com> - 0.11.3-0
- Fix broken CI: pin AUR deploy action to v4.1.3 (no floating v4 tag
  exists), add build-essential to the PPA workflow's installed
  packages, fix a curl flag conflict in the COPR trigger workflow

* Mon Jul 06 2026 Yann Masoch <231734284+yannmasoch@users.noreply.github.com> - 0.11.2-0
- Trigger COPR/AUR/Ubuntu PPA/openSUSE OBS builds directly on version tag
  push instead of a manually-published GitHub release
- Auto-create a GitHub Release with changelog notes on tag push

* Sun Jul 06 2026 Yann Masoch <231734284+yannmasoch@users.noreply.github.com> - 0.11.1-0
- Add Ubuntu PPA packaging, sync EXT_VERSION with pyproject.toml

* Sun Jul 05 2026 Yann Masoch <231734284+yannmasoch@users.noreply.github.com> - 0.11.0-0
- Add Makefile and AUR/Fedora/openSUSE packaging

* Sun Jul 05 2026 Yann Masoch <231734284+yannmasoch@users.noreply.github.com> - 0.10.1-0
- Initial package
