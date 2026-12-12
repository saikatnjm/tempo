ARTICLE = {
    'order': 1,
    'slug': 'ubuntu-task-manager',
    'name': 'Task manager on Ubuntu',
    'teaser': 'Where the Windows Task Manager lives on Ubuntu, its shortcut, and how to end a frozen app.',
    'title': 'Ubuntu Task Manager: equivalent, shortcut and commands | Tempo',
    'description': 'Looking for Task Manager on Ubuntu? Open System Monitor, bind Ctrl+Shift+Esc, end frozen apps, use top or ps, and check GPU use. A short guide.',
    'h1': 'Task Manager on Ubuntu: where it is and how to use it',
    'lead': 'Ubuntu\'s Task Manager is called System Monitor. Press the Super key, type "System Monitor" and press Enter; the shortcuts and terminal commands below cover the rest.',
    'published': '2026-12-12', 'updated': '2026-12-12',
    'sections': [
        ('open', 'Open the Ubuntu Task Manager (System Monitor)', '''
  <p>On Ubuntu with GNOME, the program that does what the Windows Task Manager does is <b>System Monitor</b>. It is normally installed already. To open it, press the <b>Super</b> key (the one with the Windows logo), type <b>System Monitor</b> and press Enter. From a terminal, the command is:</p>
  <pre><code>gnome-system-monitor</code></pre>
  <p>It has three tabs:</p>
  <ul>
    <li><b>Processes</b>: every running program, with its processor use, memory and process number (PID). Click a column heading to sort. Right-click the heading row to add or remove columns. This is where you find <i>RAM usage by process</i>: sort by the memory column.</li>
    <li><b>Resources</b>: live graphs of processor, memory and swap, and network traffic.</li>
    <li><b>File Systems</b>: your disks and how full they are.</li>
  </ul>
'''),
        ('shortcut', 'The shortcut: Ctrl+Alt+Delete or Ctrl+Shift+Esc', '''
  <p>Ubuntu has no ready-made shortcut for System Monitor, but you can add one in a minute:</p>
  <ol>
    <li>Open <b>Settings</b> and choose <b>Keyboard</b>.</li>
    <li>Open the keyboard shortcuts list (on Ubuntu 22.04 the button is called <b>View and Customize Shortcuts</b>), then choose <b>Custom Shortcuts</b> and press <b>+</b>.</li>
    <li>Name: <code>System Monitor</code>. Command: <code>gnome-system-monitor</code>.</li>
    <li>Click <b>Set Shortcut</b> and press the keys you want, for example Ctrl+Shift+Esc, the same as on Windows.</li>
  </ol>
  <p><b>About Ctrl+Alt+Delete.</b> On a stock GNOME 42 desktop (Ubuntu 22.04) this combination is already used: it opens the log-out dialog. You can confirm it in a terminal:</p>
  <pre><code>gsettings get org.gnome.settings-daemon.plugins.media-keys logout</code></pre>
  <p>On a default install this prints <code>['&lt;Control&gt;&lt;Alt&gt;Delete']</code>. If you want Ctrl+Alt+Delete for System Monitor, first free it: in the same shortcuts list, under <b>System</b>, find <b>Log out</b> and give it another key, or press Backspace to clear it. Then assign Ctrl+Alt+Delete to your custom shortcut. If a combination is still taken, Settings will tell you which shortcut holds it.</p>
  <p>Ctrl+Shift+Esc is the easier choice, because it is free on a default install.</p>
'''),
        ('frozen', 'End a frozen app', '''
  <p>The usual way, and the safest:</p>
  <ol>
    <li>Open System Monitor and go to <b>Processes</b>.</li>
    <li>Find the app (sort by processor use if the whole computer is slow).</li>
    <li>Right-click it and choose <b>End Process</b>. This asks the program to quit politely.</li>
    <li>If it still does not go, right-click again and choose <b>Kill Process</b>, which stops it at once. Unsaved work in that program is lost.</li>
  </ol>
  <p>From a terminal, the same two steps are <code>kill</code> and <code>kill -9</code>, using the process number from <code>top</code> or <code>ps</code>:</p>
  <pre><code>kill 12345
kill -9 12345
pkill firefox</code></pre>
  <p><code>pkill</code> works by name. Replace <code>12345</code> and <code>firefox</code> with your own process number and program.</p>
  <h3>What about xkill?</h3>
  <p><code>xkill</code> turns the mouse pointer into a cross; you click a window and it is closed. It is a tool of the X11 display system. Ubuntu 22.04 uses Wayland by default, where <code>xkill</code> only works on windows that run through the X11 compatibility layer, so it can fail to close a normal app. If you log in with the "Ubuntu on Xorg" session, it works as it always did. On Wayland, System Monitor is the dependable choice.</p>
'''),
        ('terminal', 'Task manager commands for the terminal', '''
  <p>If you prefer the keyboard, or you are logged in over SSH, these work in any terminal.</p>
  <h3>top</h3>
  <pre><code>top</code></pre>
  <p>Installed everywhere. It refreshes by itself. Press <code>P</code> to sort by processor, <code>M</code> to sort by memory, <code>k</code> to kill a process (it asks for the number) and <code>q</code> to quit.</p>
  <h3>htop</h3>
  <p>A friendlier version with colour and mouse support. It is often not installed; on Ubuntu you add it with:</p>
  <pre><code>sudo apt install htop</code></pre>
  <p>Then run <code>htop</code>. Press F6 to choose the sort column, F9 to kill and F10 to quit.</p>
  <h3>ps</h3>
  <p><code>ps</code> prints a list once and exits, which is handy for a quick look or for scripts. The ten busiest processes by processor:</p>
  <pre><code>ps aux --sort=-%cpu | head</code></pre>
  <p>And by memory, which answers "Ubuntu RAM usage by process":</p>
  <pre><code>ps aux --sort=-%mem | head</code></pre>
  <p>The first line is the heading row, so you see nine processes plus the heading. Use <code>head -n 11</code> for ten. The long lines are the full command of each program; add <code>| cut -c1-120</code> to shorten them.</p>
'''),
        ('gpu', 'GPU usage on Ubuntu', '''
  <p>Here the answer is less comfortable. On Ubuntu 22.04, GNOME System Monitor (version 42) does not show graphics card use: it has no GPU column or graph. Newer versions of GNOME have been adding more, but do not count on it, and check yours before relying on it. For now, a separate tool is the dependable way, and which one depends on your card:</p>
  <div class="scroll"><table>
    <tr><th>Card</th><th>Tool</th></tr>
    <tr><td>NVIDIA</td><td><code>nvidia-smi</code> (comes with the NVIDIA driver) or <code>nvtop</code></td></tr>
    <tr><td>Intel</td><td><code>intel_gpu_top</code> (in the <code>intel-gpu-tools</code> package)</td></tr>
    <tr><td>AMD</td><td><code>nvtop</code>, or <code>amdgpu_top</code></td></tr>
  </table></div>
  <p>Most of these are separate packages, so you may need to install them first; look up the package for your Ubuntu release. They run in a terminal. Some need <code>sudo</code> to read the card.</p>
'''),
        ('compare', 'Windows Task Manager and Ubuntu System Monitor side by side', '''
  <div class="scroll"><table>
    <tr><th>On Windows</th><th>On Ubuntu</th></tr>
    <tr><td>Processes tab</td><td>System Monitor, Processes tab</td></tr>
    <tr><td>Performance tab</td><td>System Monitor, Resources tab</td></tr>
    <tr><td>End task</td><td>Right-click, End Process or Kill Process</td></tr>
    <tr><td>Ctrl+Shift+Esc</td><td>A custom shortcut that runs <code>gnome-system-monitor</code></td></tr>
    <tr><td>GPU column</td><td>A separate tool such as <code>nvtop</code></td></tr>
  </table></div>
'''),
        ('which', 'Which one should you use?', '''
  <p>For everyday use, System Monitor is enough: it is a window, it has a mouse-friendly kill button and it needs nothing installed. Use <code>top</code> when you have no desktop to click on, such as over SSH, and <code>htop</code> if you like its layout. Use <code>ps</code> when you want a one-off list you can copy into a message or a bug report.</p>
  <p>One habit helps with all of them: when the computer feels slow, sort by processor first, then by memory. A single program at the top of either list is usually the cause. If the list looks normal and the machine is still slow, check the memory and swap lines in the Resources tab, since a full memory makes everything slow without any one program standing out.</p>
'''),
    ],
    'tempo_h2': 'A lighter way: see what is busy without opening anything',
    'tempo_text': 'System Monitor is a window you have to open, and you only open it once something already feels slow. Tempo is a free, super light GNOME Shell extension that keeps the answer in the top bar: two rings, one for processor use and one for memory use, always visible. Click it and its menu lists processor speed and load, memory and swap, temperatures, fans, network speed and the <b>four busiest apps</b>. It does not replace System Monitor for ending a process or for a full list of programs; it tells you at a glance whether you need to open it. Tempo works on GNOME 42 to 51, so Ubuntu 22.04 included, and every part has its own switch.',
    'faq': [
        ('What is the Task Manager on Ubuntu?', 'It is GNOME System Monitor. Press the Super key, type System Monitor and press Enter, or run gnome-system-monitor in a terminal.'),
        ('What is the Ubuntu shortcut for Task Manager?', 'There is none by default. In Settings, Keyboard, Custom Shortcuts, add a shortcut that runs gnome-system-monitor and give it Ctrl+Shift+Esc or another combination.'),
        ('Why does Ctrl+Alt+Delete log me out on Ubuntu?', 'On a default GNOME 42 desktop, Ctrl+Alt+Delete is the key for the log-out dialog. You can give Log out another key in Settings, Keyboard, shortcuts, System, and then use Ctrl+Alt+Delete for System Monitor.'),
        ('How do I close a frozen program on Ubuntu?', 'Open System Monitor, right-click the program in the Processes tab and choose End Process, or Kill Process if it does not quit. In a terminal, use kill with the process number, or pkill with the program name.'),
        ('Does xkill work on Ubuntu 22.04?', 'Only on X11 windows. Ubuntu 22.04 uses Wayland by default, where xkill may not be able to close a normal app. In the Ubuntu on Xorg session it works as before.'),
        ('Can System Monitor show GPU usage?', 'Not in version 42, which comes with Ubuntu 22.04. Use nvtop or nvidia-smi for NVIDIA, intel_gpu_top for Intel, and nvtop or amdgpu_top for AMD.'),
    ],
    'related': ['system-monitor', 'cpu-temperature', 'fan-control'],
}
