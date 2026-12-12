ARTICLE = {
    'order': 5,
    'slug': 'gnome-system-monitor-extensions',
    'name': 'System monitor extensions',
    'teaser': 'Vitals, Astra Monitor, TopHat, system-monitor-next, Resource Monitor and Tempo, compared fairly.',
    'title': 'Best system monitor extension for GNOME compared | Tempo',
    'description': 'A fair comparison of GNOME top-bar system monitor extensions: Vitals, Astra Monitor, TopHat, system-monitor-next, Resource Monitor and Tempo.',
    'h1': 'The best system monitor extension for GNOME: six compared',
    'lead': 'There is no single best one: Vitals gives you the most sensor numbers, Astra Monitor the most settings and detail, and Tempo the calmest top bar. This page says what each one shows, what it needs and who it suits, as of December 2026.',
    'published': '2026-12-12', 'updated': '2026-12-12',
    'sections': [
        ('how', 'How this comparison was made', '''
  <p>Every statement about another extension comes from its page on extensions.gnome.org or its README on GitHub, read in December 2026. I did not benchmark any of them, so this page says nothing about how much processor time they use. Where a page did not say something, I left it out rather than guess. Extensions change often, so check the links on each page before you decide.</p>
  <p>I make Tempo, so I am not neutral. I have tried to be fair, and to say plainly where the others do more.</p>
'''),
        ('vitals', 'Vitals', '''
  <p><b>What it shows.</b> Temperature, voltage, fan speed, memory, processor load, network speed and storage. Each group has a menu with the individual readings, and you choose which ones sit in the top bar. It describes itself as a "one stop shop to monitor all of your vital sensors".</p>
  <p><b>Look.</b> Mostly numbers next to small symbolic icons. Its README mentions two icon sets, "Original Theme" and "GNOME Theme".</p>
  <p><b>GNOME versions.</b> The current release on extensions.gnome.org lists GNOME 45 to 51, and older releases cover earlier versions.</p>
  <p><b>Needs.</b> On Ubuntu and Debian the README asks for <code>gir1.2-gtop-2.0</code> and <code>lm-sensors</code>. On Fedora it lists <code>libgtop2-devel</code> and <code>lm_sensors</code>.</p>
  <p><b>Suits you if</b> you want many hardware readings as plain numbers: temperatures, voltages and fans together. Nothing else here lists as many sensors by default.</p>
  <p><b>A note on "no data" for fans.</b> Vitals reads sensors through hwmon (lm-sensors) and libgtop. Its README has no section on missing fans, so I cannot say why a particular machine shows nothing. A useful first step on any extension is to run <code>sensors</code> in a terminal: if your fan does not appear there, no extension can show it.</p>
'''),
        ('astra', 'Astra Monitor', '''
  <p><b>What it shows.</b> Processor, graphics card, memory, disk, network and sensor readings. More detail appears in a menu when you hover over a resource. You choose what to monitor and how it is displayed, and its README says it queries resources only when needed.</p>
  <p><b>Look.</b> Highly configurable: you choose what is shown and how. Its README links screenshots rather than describing the graphs and layout, and notes they may be out of date.</p>
  <p><b>GNOME versions.</b> GNOME 45 to 51 on extensions.gnome.org (the README says 45 or higher).</p>
  <p><b>Needs.</b> Nothing required; the README says it works without extra dependencies. Some features are optional: libgtop is recommended as a data source, <code>nethogs</code> is needed for network use per process (and needs elevated rights), and graphics monitoring may use <code>amdgpu_top</code> (AMD), <code>nvidia-smi</code> (NVIDIA) or <code>intel_gpu_top</code> (Intel, for extra detail).</p>
  <p><b>Suits you if</b> you like to tune things: which metrics, how they look, and what the menus show, including graphics cards. It does more than any other extension here when it comes to settings and detail.</p>
'''),
        ('tophat', 'TopHat', '''
  <p><b>What it shows.</b> Processor, memory, disk and network activity in the top bar, described by its author as "an elegant system resource monitor".</p>
  <p><b>Look.</b> Compact indicators in the top bar. Its README shows a screenshot and does not describe the style in words.</p>
  <p><b>GNOME versions.</b> The latest release lists GNOME 45 to 50 on extensions.gnome.org. Older GNOME versions (3.32 to 44) are in a separate legacy branch.</p>
  <p><b>Needs.</b> Its README lists a reasonably recent Linux kernel and NetworkManager, which it uses to monitor network devices. I could not confirm from the README whether any extra libraries are needed on your distribution, so check its install notes.</p>
  <p><b>Suits you if</b> you want the four basics (processor, memory, disk, network) in a tidy, familiar form and no sensor list.</p>
'''),
        ('smn', 'system-monitor-next', '''
  <p><b>What it shows.</b> Memory, processor, disk, battery and network rates in the top bar. It is a fork of the older "system-monitor" applet by paradoxxxzero, and has a standard view and an expanded view.</p>
  <p><b>GNOME versions.</b> The latest release on extensions.gnome.org lists GNOME 45 to 51. A separate branch covers versions before 45.</p>
  <p><b>Needs.</b> More than the others. For Ubuntu and Debian its README lists <code>gir1.2-gtop-2.0</code>, <code>gir1.2-nm-1.0</code>, <code>gir1.2-clutter-1.0</code> and <code>gnome-system-monitor</code>. For thermal and fan readings it suggests <code>lm-sensors</code>, and <code>nvidia-smi</code> for NVIDIA memory.</p>
  <p><b>Suits you if</b> you want a classic multi-graph monitor with an expanded view, and do not mind installing a few packages.</p>
'''),
        ('resource', 'Resource Monitor', '''
  <p><b>What it shows.</b> Processor usage, frequency and temperature; memory and swap; disk activity and space; network traffic; and graphics usage, memory and temperature. Which readings appear depends on your hardware and drivers.</p>
  <p><b>Look.</b> A single indicator in the top bar. In its settings you pick the resources, their position, units, colours and number format.</p>
  <p><b>GNOME versions.</b> GNOME 45 to 51 according to its README, with older versions on separate branches.</p>
  <p><b>Needs.</b> The README does not list system packages. Dash to Panel is needed only if you want the indicator on several panels.</p>
  <p><b>Suits you if</b> you want one compact line of readings that you can arrange yourself, including frequency and graphics numbers.</p>
'''),
        ('tempo', 'Tempo', '''
  <p><b>What it shows.</b> Two rings in the top bar, one for processor use and one for memory use, plus the processor temperature, which turns amber above 75 &deg;C and red above 85 &deg;C. Network speed is available too (off by default). One click opens a menu with processor speed and load, memory and swap, graphics and disk temperature, every fan, network speed and the four busiest apps.</p>
  <p><b>Look.</b> Rings instead of numbers, in four palettes (one of them plain, in the top bar's own text colour). Two optional floating panels can sit on the desktop: a system panel, as rings or bars, and a music visualizer. There is also an optional music visualizer in the top bar itself.</p>
  <p><b>GNOME versions.</b> 42 to 51, so it also covers the older releases that several of the others have dropped.</p>
  <p><b>Needs.</b> Nothing besides the extension. There is no compiled code and no background service, unless you choose to add the optional fan control.</p>
  <p><b>Cost.</b> From <code>make bench</code>, the project's own test (percent of one processor core, on a 2019 laptop with GNOME Shell 42): the rings, temperature and network speed add nothing measurable; the floating system panel adds 0.2 %. Moving with music is the part that costs: 1.4 % for the level line at the default rate. These are Tempo's figures only, and say nothing about the others.</p>
  <p><b>Where it does less.</b> Tempo keeps no history charts, no per-process network view and no long list of voltages. If you want many numbers, Vitals or Astra Monitor will serve you better.</p>
  <p><b>Suits you if</b> you want a quiet glance-and-go top bar, an extension with nothing else to install, or a music visualizer and floating panels from the same extension.</p>
'''),
        ('table', 'At a glance', '''
  <div class="scroll"><table>
    <thead><tr><th>Extension</th><th>Shows</th><th>Style</th><th>GNOME</th><th>Extra packages</th></tr></thead>
    <tbody>
      <tr><td>Vitals</td><td>Temperature, voltage, fans, memory, processor, network, storage</td><td>Numbers and icons</td><td>45 to 51 (older releases for earlier versions)</td><td>libgtop and lm-sensors (per README)</td></tr>
      <tr><td>Astra Monitor</td><td>Processor, graphics, memory, disk, network, sensors</td><td>Very configurable, detailed menus</td><td>45 to 51</td><td>None required; some optional tools</td></tr>
      <tr><td>TopHat</td><td>Processor, memory, disk, network</td><td>Compact activity indicators</td><td>45 to 50 (legacy branch for 3.32 to 44)</td><td>NetworkManager; see its README</td></tr>
      <tr><td>system-monitor-next</td><td>Memory, processor, disk, battery, network</td><td>Standard and expanded views</td><td>45 to 51</td><td>libgtop, libnm, clutter and gnome-system-monitor (per README)</td></tr>
      <tr><td>Resource Monitor</td><td>Processor, memory, disk, network, graphics</td><td>One indicator you arrange yourself</td><td>45 to 51</td><td>None listed</td></tr>
      <tr><td>Tempo</td><td>Processor and memory rings, temperature, network, fans, music</td><td>Calm rings, optional floating panels</td><td>42 to 51</td><td>None</td></tr>
    </tbody>
  </table></div>
'''),
        ('choose', 'Which should you pick?', '''
  <ul>
    <li><b>I want every sensor as a number:</b> Vitals.</li>
    <li><b>I want to configure everything:</b> Astra Monitor.</li>
    <li><b>I want just processor, memory, disk and network:</b> TopHat or Resource Monitor.</li>
    <li><b>I like the classic multi-graph look:</b> system-monitor-next.</li>
    <li><b>I want a calm top bar, or I am on GNOME 42 to 44:</b> Tempo.</li>
  </ul>
  <p>On Ubuntu 24.04 (GNOME 46) and newer releases, all six work according to the version lists above. You can also install two and compare them, but turn one off while you do, so the top bar does not show the same numbers twice.</p>
'''),
    ],
    'tempo_h2': 'A lighter way: calm rings in the top bar',
    'tempo_text': 'If you would rather glance than read, Tempo shows processor and memory as two rings, the temperature beside them, and keeps the rest one click away. It is free, needs nothing besides the extension, and every part has its own switch.',
    'faq': [
        ('What is the best system monitor extension for GNOME?', 'It depends on what you want to see. Vitals lists the most sensors as numbers, Astra Monitor offers the most settings and detail, and Tempo keeps the top bar calm with rings. The table on this page compares all six.'),
        ('Which system monitor extensions work on Ubuntu?', 'All six on this page list GNOME 45 or newer, which includes Ubuntu 24.04 and later. Tempo also lists GNOME 42 to 44, so it covers older Ubuntu releases such as 22.04.'),
        ('What is an alternative to Vitals?', 'Astra Monitor and Resource Monitor show similar readings with more settings, and Tempo shows fewer readings in a calmer form. Which fits depends on whether you want more numbers or fewer.'),
        ('Why does Vitals show no data for my fan?', 'Vitals reads fans through lm-sensors and hwmon. Run sensors in a terminal: if no fan appears there, your hardware does not expose it in the usual way and no extension can show it. If it appears there but not in Vitals, ask on the Vitals issue tracker.'),
        ('Do these extensions need extra packages?', 'Some do. Vitals and system-monitor-next list libgtop and other packages in their READMEs, while Astra Monitor works without extras and uses optional tools for some features. Tempo needs nothing besides the extension.'),
    ],
    'related': ['system-monitor', 'cpu-temperature', 'fan-control'],
}
