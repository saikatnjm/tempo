ARTICLE = {
    'order': 2,
    'slug': 'check-cpu-temperature-linux',
    'name': 'Check CPU temperature',
    'teaser': 'Read your CPU temperature on Linux from the terminal, with or without installing anything.',
    'title': 'How to check CPU temperature in Linux (terminal and GUI) | Tempo',
    'description': 'Check your CPU temperature in Linux with sensors, or a one-line command that needs no install. What is normal, what is too hot, and what to do about it.',
    'h1': 'How to check your CPU temperature in Linux',
    'lead': 'The quickest way is to run <code>sensors</code> in a terminal and look for <b>Tctl</b> (AMD) or <b>Package id 0</b> (Intel). If you would rather not install anything, the kernel publishes the same numbers in plain files, and one command below prints them.',
    'published': '2026-12-12', 'updated': '2026-12-12',
    'sections': [
        ('sensors', 'Option 1: the sensors command', '''
  <p><code>sensors</code> comes from the <b>lm-sensors</b> package. On Ubuntu and Debian:</p>
  <pre><code>sudo apt install lm-sensors
sensors</code></pre>
  <p>On Fedora the package has the same name (<code>sudo dnf install lm_sensors</code>), and on Arch it is <code>lm_sensors</code> too.</p>
  <p>You may read that you must first run <code>sudo sensors-detect</code>. On modern kernels this is usually not needed: the drivers for common processors, graphics cards and NVMe disks load by themselves, and <code>sensors</code> already shows them. Run <code>sensors-detect</code> only if <code>sensors</code> prints nothing useful, for example on an older or unusual board. It asks a lot of questions; the default answers are fine.</p>
  <p>The output has one block per chip. Here is the part that matters on a Ryzen laptop:</p>
  <pre><code>k10temp-pci-00c3
Adapter: PCI adapter
Tctl:         +72.0°C</code></pre>
  <p>To keep it on screen and updating every two seconds:</p>
  <pre><code>watch -n 2 sensors</code></pre>
  <p>Press <b>Ctrl+C</b> to stop. If you use Fahrenheit, <code>sensors -f</code> prints that instead.</p>
'''),
        ('no-install', 'Option 2: read the files, with nothing to install', '''
  <p>Linux publishes every temperature it knows as a small text file, in thousandths of a degree Celsius. This command lists each sensor with its chip name and label, in degrees:</p>
  <pre><code>for t in /sys/class/hwmon/hwmon*/temp*_input; do
  printf '%s %s %s °C\\n' "$(cat "${t%/*}/name")" "$(cat "${t%_input}_label" 2&gt;/dev/null)" "$(( $(cat "$t") / 1000 ))"
done</code></pre>
  <p>It needs no root and works in bash and zsh. On a Ryzen laptop it prints lines like these:</p>
  <pre><code>nvme Composite 48 °C
k10temp Tctl 72 °C
amdgpu edge 72 °C</code></pre>
  <p>Some chips have no label file; then the label column is simply empty. The number is rounded down to whole degrees.</p>
  <p>Many machines, mostly Intel ones, also have thermal zones, which you can read like this:</p>
  <pre><code>for z in /sys/class/thermal/thermal_zone*; do echo "$(cat $z/type) $(( $(cat $z/temp) / 1000 )) °C"; done</code></pre>
  <p>Not every computer has them. If the folder does not exist you will see a "No such file" message, which is normal; the <code>hwmon</code> command above is the more reliable one.</p>
'''),
        ('which', 'Which line is the CPU?', '''
  <p>A computer has many sensors, so the list can look confusing. These are the names to look for:</p>
  <div class="scroll"><table>
    <thead><tr><th>Processor</th><th>Chip name</th><th>Line to read</th></tr></thead>
    <tbody>
      <tr><td>AMD</td><td><code>k10temp</code></td><td><b>Tctl</b> (the control temperature; Ryzen processors may also show Tdie or Tccd lines)</td></tr>
      <tr><td>Intel</td><td><code>coretemp</code></td><td><b>Package id 0</b>, the whole processor; the Core lines are the individual cores</td></tr>
    </tbody>
  </table></div>
  <p>Other lines belong to other parts: <code>amdgpu</code> or <code>nouveau</code> is the graphics chip, <code>nvme</code> is the disk, and some laptops add their own chip (Dell's is <code>dell_smm</code>) with a "CPU" line of its own. When in doubt, trust the processor's own chip, <code>k10temp</code> or <code>coretemp</code>.</p>
'''),
        ('gpu-disk', 'Graphics card and disk temperature', '''
  <p>Both are already in the list above if the drivers are loaded: look for <code>amdgpu</code>, <code>nouveau</code> and <code>nvme</code>. A few more ways:</p>
  <ul>
    <li><b>NVIDIA graphics:</b> with the proprietary driver, <code>nvidia-smi --query-gpu=temperature.gpu --format=csv</code> prints the temperature in °C.</li>
    <li><b>NVMe disk:</b> the <code>nvme</code> line in <code>sensors</code> (Composite) is the number to watch. <code>sudo nvme smart-log /dev/nvme0</code> shows more, but it needs root and the <code>nvme-cli</code> package.</li>
  </ul>
'''),
        ('normal', 'What is normal, and what is too hot?', '''
  <p>It depends on the chip, so treat these as rough guides and check your processor's maker for the exact limit:</p>
  <ul>
    <li><b>Idle:</b> about 35 to 55 °C is typical, and laptops sit toward the top of that range.</li>
    <li><b>Under load:</b> higher, often 70 to 90 °C in a laptop during a long compile, game or video export. A brief rise is normal.</li>
    <li><b>Throttling:</b> most processors slow themselves down somewhere between about 90 and 105 °C, and shut down if that is not enough. If your computer feels slow while it is hot, this is probably why.</li>
  </ul>
  <p>The number that matters most is how it behaves over time. A machine that sits at 85 °C while you browse is a problem; one that reaches 85 °C for a minute while compiling is not.</p>
'''),
        ('overheating', 'Linux laptop overheating: a short checklist', '''
  <ol>
    <li><b>Find the busy process.</b> Run <code>top</code> (press <b>q</b> to quit) or open the system monitor and sort by processor use. One runaway browser tab or a stuck program is the most common cause.</li>
    <li><b>Check the vents.</b> Dust blocks the air path over time. Blow compressed air through the vents with the laptop off.</li>
    <li><b>Give it air.</b> A laptop on a blanket or a lap cannot breathe. A hard, flat surface, or a stand, helps.</li>
    <li><b>Change the power profile.</b> In GNOME, <b>Settings, Power</b> has a power mode; <b>Balanced</b> or <b>Power Saver</b> runs cooler than <b>Performance</b>.</li>
    <li><b>Look at the fan.</b> If the temperature is high and the fan is silent, your computer may start its fan too late; the fan speed is in <code>sensors</code> too, as <code>fan1</code>.</li>
    <li><b>Still hot at idle?</b> Dried thermal paste is possible on an older machine. That is a job for a repair shop, or for careful hands with the service manual.</li>
  </ol>
'''),
        ('gui', 'Seeing it without a terminal', '''
  <p>Typing a command is fine for a one-off check, but a temperature you have to ask for is easy to forget. On Ubuntu, the built-in <b>System Monitor</b> shows processor use, memory and disks, but not temperature. For that, a monitor that stays on screen is the easier way, and the next section is one.</p>
'''),
    ],
    'tempo_h2': 'Keep the temperature in the top bar',
    'tempo_text': 'Tempo is a free, super light GNOME Shell extension that puts your processor temperature in the top bar all the time, next to two small rings for processor and memory use. It turns <b>amber above 75 °C</b> and <b>red above 85 °C</b>, so you notice a hot laptop before it slows down. It reads the same kernel sensors as above (AMD <code>k10temp</code>, Intel <code>coretemp</code> and most ARM boards), needs nothing to set up, and can show Celsius or Fahrenheit. Click it for the graphics and disk temperature and every fan. More on the <a href="cpu-temperature.html">CPU temperature page</a>.',
    'faq': [
        ('What is the command to check CPU temperature in Linux?',
         'Run sensors in a terminal (install it with sudo apt install lm-sensors on Ubuntu or Debian) and read the Tctl line on AMD or Package id 0 on Intel. Without installing anything, read the files in /sys/class/hwmon.'),
        ('Do I need to run sensors-detect?',
         'Usually not. On modern kernels the common sensor drivers load by themselves, so sensors works right after installing. Run sensors-detect only if sensors shows no temperatures.'),
        ('What is a normal CPU temperature on Linux?',
         'Roughly 35 to 55 degrees Celsius at idle, higher under load. Most processors begin to slow themselves down between about 90 and 105 degrees, depending on the chip, so check your processor maker for the exact limit.'),
        ('Why does sensors show several temperatures?',
         'Each chip has its own sensors: the processor, the graphics chip, the disk and sometimes the laptop board. For the CPU, read Tctl on AMD (k10temp) or Package id 0 on Intel (coretemp).'),
        ('Is there a graphical way to see CPU temperature in Ubuntu?',
         'GNOME has no temperature display of its own. A GNOME Shell extension such as Tempo shows it in the top bar, and turns it amber and red when it gets hot.'),
    ],
    'related': ['cpu-temperature', 'fan-control', 'system-monitor'],
}
