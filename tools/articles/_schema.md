# Guide modules

One file per guide: `tools/articles/<name>.py` defining a single dict `ARTICLE`.
`python3 tools/site.py` turns it into `docs/<slug>.html` and adds it to the sitemap.

```python
ARTICLE = {
    'order': 1,                      # position in guide lists
    'slug': 'ubuntu-task-manager',   # file name, lower-case words with hyphens
    'name': 'Task manager on Ubuntu',            # short: crumbs, cards, link lists (≤ 30 chars)
    'teaser': 'One line for the cards (≤ 110 chars).',
    'title': 'Page title with the main search phrase first | Tempo',   # ≤ 65 chars
    'description': 'Meta description, 140–160 chars, says what the reader will learn.',
    'h1': 'The headline',
    'lead': 'Two sentences that answer the search right away.',
    'published': '2026-12-12', 'updated': '2026-12-12',
    'figure': ('menu.png', 300, 'alt text', 'caption'),   # optional, a file from docs/assets
    'sections': [                    # (id, h2, body HTML)
        ('shortcut', 'The keyboard shortcut', '''
  <p>…</p>
  <pre><code>gnome-system-monitor</code></pre>
'''),
    ],
    'tempo_h2': 'A lighter way: …',  # closing section that points to Tempo
    'tempo_text': 'One paragraph (HTML allowed); the download buttons follow it.',
    'faq': [('Question?', 'Plain-text answer, no HTML.')],   # 4–6 pairs
    'related': ['system-monitor', 'cpu-temperature'],        # 2–3 slugs of feature pages or guides
}
```

Body HTML may use: p, ul/ol/li, h3, pre/code, b, a, and tables wrapped in `<div class="scroll"><table>…</table></div>`.
Feature page slugs: system-monitor, network-speed, music-visualizer, cpu-temperature, fan-control, desktop-widgets; install guide: install.html.
