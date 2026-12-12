ARTICLE = {
    'order': 3,
    'slug': 'rainmeter-for-linux',
    'name': 'Rainmeter for Linux',
    'teaser': 'Rainmeter only runs on Windows. Here are the Linux options for desktop widgets, and what works on Wayland.',
    'title': 'Rainmeter for Linux: the best alternatives for you | Tempo',
    'description': 'Rainmeter is Windows-only. See the Linux equivalents: Conky, GNOME extensions, KDE Plasma widgets and Cinnamon desklets, and which work on Wayland.',
    'h1': 'Rainmeter for Linux: what to use instead',
    'lead': 'Rainmeter runs only on Windows, so there is no Linux version to install. What you use instead depends on your desktop: Conky works on most of them, and GNOME, KDE Plasma and Cinnamon each have their own widget systems.',
    'published': '2026-12-12', 'updated': '2026-12-12',
    'figure': ('float-both.png', 700, 'Tempo\'s floating system panel with three rings and a fan, next to the visualizer panel with segmented bars, on a Linux desktop', 'Two floating panels on the GNOME desktop: the system panel as rings, and the music visualizer as bars.'),
    'sections': [
        ('short-answer', 'The short answer', '''
  <p>Rainmeter is a Windows program, and its skins do not run on Linux. People who want the same thing, small live readouts sitting on the desktop, usually pick one of these:</p>
  <ul>
    <li><b>Conky</b>, if you like editing a text file and want full control. It works on many desktops.</li>
    <li><b>Your desktop's own widgets</b>, if you want something that is simple to install: Plasma widgets on KDE, desklets on Cinnamon (Linux Mint), or a GNOME Shell extension on GNOME (Ubuntu, Fedora, Debian).</li>
  </ul>
  <p>The right choice mostly depends on the desktop you already have, and on whether you use Wayland or X11.</p>
'''),
        ('conky', 'Conky: powerful, but it is configuration work', '''
  <p>Conky is the classic answer to "Rainmeter for Linux". It is a free program that draws text, bars and graphs on the desktop, and you describe what it shows in a configuration file. It can show almost anything the system can tell you, and there are many ready-made configurations to copy from.</p>
  <p>Two things to know before you start:</p>
  <ul>
    <li><b>It takes some work.</b> You edit a configuration file, restart Conky, look, and edit again. Many people enjoy this; others find it a chore.</li>
    <li><b>Wayland is its weak spot.</b> Conky draws its own window, and Wayland does not let a normal program choose where its window goes. Conky has some Wayland support, but it has to be built with it, and reports on GNOME include widgets that do not appear at start-up or cannot be moved. Running it through XWayland sometimes works, and sometimes does not. Support changes between versions, so check the current state for your distribution.</li>
  </ul>
  <p>If you are on an X11 session, Conky is a very good choice. On GNOME with Wayland, which is the default on current Ubuntu and Fedora, expect to spend time on it.</p>
'''),
        ('gnome', 'GNOME: extensions that draw on the desktop', '''
  <p>GNOME Shell extensions run inside the desktop itself, so they do not have the "own window" problem that Conky has on Wayland. A few of them put things on the desktop background:</p>
  <ul>
    <li><b>Desktop Widgets</b> is a widget system for GNOME on <a href="https://extensions.gnome.org/extension/9071/desktop-widgets">extensions.gnome.org</a>. There are other extensions with similar names, such as clock-style ones, so read the description and the supported GNOME versions before installing.</li>
    <li><b>Tempo</b>, which is ours, is a light system monitor for the top bar. It can also show its readings, and a music visualizer, as floating panels on the desktop. It is described below.</li>
  </ul>
  <p>Extensions are installed from extensions.gnome.org, or from the Extensions app, and are switched on and off there. There is nothing to configure in a text file.</p>
'''),
        ('kde', 'KDE Plasma and Cinnamon have this built in', '''
  <p><b>KDE Plasma</b> has desktop widgets (called plasmoids) as a core feature. Right-click the desktop, choose to add widgets, and pick a system monitor or a clock. You can place and resize them freely. If you are on Plasma, you probably do not need anything else.</p>
  <p><b>Cinnamon</b>, the desktop of Linux Mint, has <b>desklets</b>: small items that sit on the desktop. The Cinnamon Spices site lists several system monitor desklets, for processor, memory, disks, temperature and network. They are community-made, and users' comments show that how well they work varies with the Cinnamon version, so read the comments for your Mint release first.</p>
'''),
        ('compare', 'The options side by side', '''
  <div class="scroll"><table>
    <thead><tr><th>Option</th><th>Desktop</th><th>Works on Wayland</th><th>Setup effort</th><th>What it shows</th></tr></thead>
    <tbody>
      <tr><td>Conky</td><td>Most</td><td>Partly; best on X11</td><td>Edit a configuration file</td><td>Almost anything you can script</td></tr>
      <tr><td>GNOME extensions (Tempo, Desktop Widgets)</td><td>GNOME</td><td>Yes, they run inside the shell</td><td>Install and switch on</td><td>Depends on the extension</td></tr>
      <tr><td>Plasma widgets</td><td>KDE Plasma</td><td>Yes, built in</td><td>Right-click, add</td><td>Clocks, monitors, notes and more</td></tr>
      <tr><td>Cinnamon desklets</td><td>Cinnamon (Linux Mint)</td><td>Not a concern: Cinnamon runs on X11 by default</td><td>Install from System Settings</td><td>Monitors, clocks, notes</td></tr>
    </tbody>
  </table></div>
  <p>Not every extension or desklet is equal, so treat the table as a starting point, not a verdict.</p>
'''),
        ('tempo-panels', 'Tempo\'s floating panels on GNOME', '''
  <p>Tempo is a free, light system monitor for the GNOME top bar. Its floating panels are optional and off by default. There are two:</p>
  <ul>
    <li><b>System panel:</b> processor, memory, temperature and network speed in one place, as rings or as bars. A little fan turns while your computer's real fan does.</li>
    <li><b>Visualizer panel:</b> your music, bigger. Choose bars, the same bars mirrored, or a smooth wave. A wider panel shows more bars, a taller one more segments.</li>
  </ul>
  <h3>Moving and sizing</h3>
  <p>Drag a panel to move it, on any screen. Drag its bottom-right corner to zoom it: it keeps its shape, and the rings, text and bars grow with it. Drag the right or bottom edge to change its shape. The place and size are remembered.</p>
  <h3>Where it sits and how it looks</h3>
  <p>You can put a panel on the desktop behind your windows, like a widget, or on top of them. The background can be glass, solid or clear, and there are four palettes: Ember, Aurora, Orchid and Mono.</p>
  <p>When a panel is on, it replaces that part of the top bar, so nothing is shown twice. Measured on the project's own benchmark, the floating system panel costs about 0.2 % of one processor core; the visualizer panel at 8 updates a second costs about 2.7 %.</p>
  <p>Tempo is not a scripting tool like Conky or Rainmeter: you choose from its panels and looks, you do not design your own skins. If that suits you, it is quick to set up. See the <a href="desktop-widgets.html">desktop widgets page</a> for more pictures.</p>
'''),
        ('which', 'Which one should you pick?', '''
  <ul>
    <li><b>On KDE Plasma:</b> use the built-in widgets.</li>
    <li><b>On Linux Mint with Cinnamon:</b> try the desklets.</li>
    <li><b>On Ubuntu or another GNOME desktop, and you want something that just works:</b> a GNOME extension. Tempo if you want a system monitor and music visuals; Desktop Widgets if you want clocks and similar items.</li>
    <li><b>On any desktop, and you want to design everything yourself:</b> Conky, preferably on an X11 session.</li>
  </ul>
'''),
    ],
    'tempo_h2': 'A light way to get desktop widgets on GNOME',
    'tempo_text': 'Tempo puts two rings (processor and memory) and the temperature in the top bar, and can add a floating system panel and a music visualizer panel to the desktop. Install it, open <b>Settings</b> from its menu and switch the panels on. Everything is off until you ask for it.',
    'faq': [
        ('Is there a Rainmeter for Linux?', 'No. Rainmeter is a Windows program and has no Linux version. Conky is the nearest equivalent, and KDE Plasma, Cinnamon and GNOME have their own desktop widget systems.'),
        ('What is the best Conky alternative for Wayland?', 'On GNOME, a Shell extension, because it runs inside the desktop and does not depend on placing its own window. On KDE Plasma, the built-in widgets. Conky itself has partial Wayland support, which varies by version and build.'),
        ('Does Conky work on GNOME with Wayland?', 'Sometimes. It needs a build with Wayland support, and users report widgets that do not show at start-up or that cannot be moved. Running it through XWayland works for some people. Check the current notes for your distribution.'),
        ('How do I get desktop widgets on Ubuntu?', 'Ubuntu uses GNOME, so install a GNOME Shell extension that draws on the desktop, such as Desktop Widgets or Tempo, from extensions.gnome.org or the Extensions app, and switch it on.'),
        ('Can I move and resize Tempo\'s panels?', 'Yes. Drag a panel to move it, drag its bottom-right corner to zoom it, and drag the right or bottom edge to change its shape. Its place and size are remembered.'),
    ],
    'related': ['desktop-widgets', 'system-monitor', 'music-visualizer'],
}
