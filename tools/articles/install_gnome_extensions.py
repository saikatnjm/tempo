ARTICLE = {
    'order': 4,
    'slug': 'install-gnome-extensions',
    'name': 'Install GNOME extensions',
    'teaser': 'Four ways to install a GNOME extension, and what to do when one will not load.',
    'title': 'How to install GNOME extensions: app, browser or zip | Tempo',
    'description': 'How to install GNOME Shell extensions with the Extension Manager app, extensions.gnome.org or a zip file, with notes for Ubuntu, Fedora, Debian and Arch.',
    'h1': 'How to install GNOME extensions',
    'lead': 'The easiest way is the Extension Manager app. If an extension is not listed there, install its zip file with <code>gnome-extensions install</code>. Below are all four methods, notes for the main distributions, and fixes for the usual problems.',
    'published': '2026-12-12', 'updated': '2026-12-12',
    'sections': [
        ('first', 'Before you start', '''
  <p>Check which GNOME Shell version you run, because every extension lists the versions it supports:</p>
  <pre><code>gnome-shell --version</code></pre>
  <p>Extensions only work on the GNOME desktop. On KDE, XFCE and others they do not apply. Ubuntu uses GNOME by default, so it works there too.</p>
  <p>Tempo is used as the example below. It is a free system monitor for the top bar, and its uuid (the extension's unique name) is <code>tempo@saikatnjm.github.io</code>. Replace it with the uuid of the extension you want.</p>
'''),
        ('manager', 'Method 1: the Extension Manager app', '''
  <p>Extension Manager is a small app that searches extensions.gnome.org, installs, updates and removes extensions, all in one window. It needs no browser add-on.</p>
  <ul>
    <li><b>Any distribution, with Flatpak:</b> <code>flatpak install flathub com.mattjakeman.ExtensionManager</code></li>
    <li><b>Ubuntu and Debian:</b> <code>sudo apt install gnome-shell-extension-manager</code></li>
  </ul>
  <p>Open it, choose <b>Browse</b>, search for the extension, press <b>Install</b>, then switch it on in the <b>Installed</b> tab.</p>
  <p>Extensions loaded this way come from the same place as method 2, and have been reviewed by the GNOME extensions team.</p>
'''),
        ('browser', 'Method 2: extensions.gnome.org in the browser', '''
  <p>This is the original way. Open <a href="https://extensions.gnome.org">extensions.gnome.org</a>, find the extension and move the switch to <b>On</b>. Two things must be in place first:</p>
  <ol>
    <li>The browser add-on called <b>GNOME Shell integration</b> (Firefox, Chrome, Chromium and similar).</li>
    <li>A small helper program on your computer that lets the add-on talk to GNOME. It is called <code>gnome-browser-connector</code>; on older systems the same package was called <code>chrome-gnome-shell</code>.</li>
  </ol>
  <pre><code># Fedora
sudo dnf install gnome-browser-connector

# Arch Linux
sudo pacman -S gnome-browser-connector

# Ubuntu 22.04 and other older releases
sudo apt install chrome-gnome-shell</code></pre>
  <p>Newer Ubuntu and Debian releases use <code>gnome-browser-connector</code> too; if <code>apt</code> cannot find one name, try the other. If the page says the host connector is missing after you installed it, restart the browser, or use method 1 instead, which needs no connector.</p>
'''),
        ('zip', 'Method 3: from a zip file', '''
  <p>Use this when you download an extension from its own website or from GitHub. The file name usually ends in <code>.shell-extension.zip</code>.</p>
  <ol>
    <li><b>Install it:</b>
      <pre><code>gnome-extensions install --force ~/Downloads/tempo-gnome45-plus.shell-extension.zip</code></pre>
      <p><code>--force</code> replaces an older copy if there is one. Without it, an already installed extension makes the command stop.</p></li>
    <li><b>Log out and back in.</b> On Wayland, which is the default on current Ubuntu and Fedora, GNOME Shell cannot reload itself, so this step is needed. On an X11 session you can instead press <b>Alt+F2</b>, type <code>r</code> and press Enter.</li>
    <li><b>Switch it on:</b>
      <pre><code>gnome-extensions enable tempo@saikatnjm.github.io</code></pre>
      <p>You can also use the switch in the Extensions app or Extension Manager.</p></li>
  </ol>
  <p>If you do not know the uuid, list what is installed with <code>gnome-extensions list</code>.</p>
'''),
        ('manual', 'Method 4: by hand, without any tool', '''
  <p>A zip is just a folder of files. You can unpack it yourself:</p>
  <pre><code>mkdir -p ~/.local/share/gnome-shell/extensions/tempo@saikatnjm.github.io
unzip tempo-gnome45-plus.shell-extension.zip -d ~/.local/share/gnome-shell/extensions/tempo@saikatnjm.github.io</code></pre>
  <p>One rule matters: the folder name must be exactly the <code>uuid</code> written in the extension's <code>metadata.json</code>. If the two differ, GNOME ignores the extension. Check with:</p>
  <pre><code>grep uuid ~/.local/share/gnome-shell/extensions/*/metadata.json</code></pre>
  <p>Then log out and in and enable it as in method 3. Extensions you install for yourself live in your home folder; the folder <code>/usr/share/gnome-shell/extensions</code> is for extensions installed by your distribution's package manager.</p>
'''),
        ('distros', 'Notes for each distribution', '''
  <div class="scroll"><table>
    <thead><tr><th>Distribution</th><th>Extension Manager</th><th>Extensions app</th><th>Browser connector</th></tr></thead>
    <tbody>
      <tr><td>Ubuntu</td><td><code>gnome-shell-extension-manager</code></td><td><code>gnome-shell-extension-prefs</code></td><td><code>chrome-gnome-shell</code> (22.04), <code>gnome-browser-connector</code> (newer)</td></tr>
      <tr><td>Debian</td><td><code>gnome-shell-extension-manager</code> (Bookworm and newer)</td><td><code>gnome-shell-extension-prefs</code></td><td><code>chrome-gnome-shell</code> or <code>gnome-browser-connector</code>, depending on release</td></tr>
      <tr><td>Fedora</td><td>Flathub, or the Fedora repositories</td><td><code>gnome-extensions-app</code></td><td><code>gnome-browser-connector</code></td></tr>
      <tr><td>Arch</td><td>Flathub, or <code>extension-manager</code></td><td>see the note below</td><td><code>gnome-browser-connector</code></td></tr>
    </tbody>
  </table></div>
  <p>The <b>Extensions</b> app is GNOME's own small tool. It switches extensions on and off, opens their settings and removes them, but it cannot search for new ones. That is why people add Extension Manager or the browser method on top. Package names change between releases, so if one is not found, search your package manager (for example <code>apt search gnome-shell-extension</code> or <code>dnf search gnome-extensions</code>).</p>
  <p><b>Fedora and Ubuntu</b> ship Wayland by default, so always log out and in after installing from a zip. <b>Debian</b> may start with fewer GNOME packages than Ubuntu; add <code>gnome-shell-extension-prefs</code> if the Extensions app is missing. <b>Arch</b> has Extension Manager as <code>extension-manager</code> and gives you the newest GNOME very quickly, so check an extension's supported versions before updating the system.</p>
'''),
        ('trouble', 'When something does not work', '''
  <h3>"Extension is not compatible with this version"</h3>
  <p>The extension's <code>metadata.json</code> lists the GNOME Shell versions it was written for, in a line like <code>"shell-version": ["45", "46"]</code>. Compare it with your version from <code>gnome-shell --version</code>. If yours is missing, look for another build of the extension. Tempo, for example, has two zips: one for GNOME 45 and newer, one for GNOME 42, 43 and 44. Editing the list by hand can make it load, but it may also crash or misbehave, so only do that as a test.</p>
  <h3>It is installed but nothing appears</h3>
  <p>Most often you have not logged out and in yet. Otherwise check the state:</p>
  <pre><code>gnome-extensions info tempo@saikatnjm.github.io</code></pre>
  <p>The line <b>State</b> says ENABLED, DISABLED, ERROR or OUT OF DATE. "Out of date" is the version problem above.</p>
  <h3>Every extension is switched off</h3>
  <p>A master switch can turn all user extensions off. Look at it with:</p>
  <pre><code>gsettings get org.gnome.shell disable-user-extensions</code></pre>
  <p>If it says <code>true</code>, turn it back with <code>gsettings set org.gnome.shell disable-user-extensions false</code>. The Extensions app shows the same thing as a switch at the top of its window.</p>
  <h3>Extensions turned off after an update</h3>
  <p>After a GNOME or system upgrade, GNOME turns off extensions that do not list the new version. Update the extension from Extension Manager, or install a newer zip, then enable it again. Until the author publishes one, you must wait.</p>
  <h3>See the real error</h3>
  <p>Run this in a terminal, then log in again or enable the extension while it runs:</p>
  <pre><code>journalctl -f -o cat /usr/bin/gnome-shell</code></pre>
  <p>Lines naming the extension's uuid and a file show what failed. The extension's author will usually want those lines in a bug report.</p>
'''),
        ('remove', 'How to uninstall an extension', '''
  <pre><code>gnome-extensions uninstall tempo@saikatnjm.github.io</code></pre>
  <p>Or open the Extensions app or Extension Manager and choose <b>Remove</b>. This only removes extensions you installed yourself; those that came with your distribution have to be switched off instead (<code>gnome-extensions disable &lt;uuid&gt;</code>). To pause an extension without removing it, disable it; <code>enable</code> brings it back with its settings.</p>
'''),
        ('tempo', 'Installing Tempo as an example', '''
  <p>Tempo is not yet on extensions.gnome.org, so you install it from a zip (method 3). Download the file for your GNOME Shell version and follow the steps above, using the uuid <code>tempo@saikatnjm.github.io</code>:</p>
  <ul>
    <li><b>GNOME 45 and newer:</b> <code>tempo-gnome45-plus.shell-extension.zip</code></li>
    <li><b>GNOME 42, 43 and 44:</b> <code>tempo-gnome42-44.shell-extension.zip</code></li>
  </ul>
  <p>The Tempo <a href="install.html">install guide</a> has the same steps with the download links, plus updating and removing it.</p>
'''),
    ],
    'tempo_h2': 'Want something for the top bar?',
    'tempo_text': 'Tempo is a free extension that shows processor, memory, temperature and network speed in the GNOME top bar as small rings, and keeps its own cost close to zero. It works on GNOME 42 to 51, and you can install it with any method above. Its <a href="install.html">install guide</a> lists the exact commands.',
    'faq': [
        ('Do I need the browser add-on to install GNOME extensions?',
         'No. The Extension Manager app and the zip method work without a browser add-on. The add-on and the connector package are only needed to install from extensions.gnome.org in the browser.'),
        ('Why must I log out after installing an extension?',
         'On Wayland, GNOME Shell cannot be restarted without ending your session, and it loads new extensions only at start. On an X11 session you can press Alt+F2, type r and press Enter instead.'),
        ('Where do GNOME extensions get installed?',
         'Extensions you install yourself go to ~/.local/share/gnome-shell/extensions/<uuid>. Extensions from your distribution are in /usr/share/gnome-shell/extensions.'),
        ('What is the GNOME Extensions app?',
         'It is GNOME\'s own small app for switching extensions on and off, opening their settings and removing them. It cannot search for new ones; Extension Manager can.'),
        ('How do I fix "extension is not compatible with this version"?',
         'Compare the shell-version list in the extension\'s metadata.json with the output of gnome-shell --version. If your version is not listed, install a build made for it, or wait for the author to add support.'),
    ],
    'related': ['system-monitor', 'cpu-temperature'],
}
