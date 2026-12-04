"""Generate standalone interactive Semantic UI dashboard for GitHub Pages."""

from pathlib import Path
from git_ai_tracer.models import ScanSummary


def generate_dashboard_html(summary: ScanSummary, output_path: str = "docs/index.html") -> str:
    """Generate single-page responsive Semantic UI dashboard with dark/light modes."""
    out = Path(output_path)
    out.parent.mkdir(parents=True, exist_ok=True)

    summary_json = summary.model_dump_json()
    target_display = summary.target_identifier or "Ecosystem"
    last_scanned = summary.scan_timestamp[:16].replace("T", " ")

    claude_stat = (
        f"{summary.ecosystem_counts.get('Claude Code', 0):,}"
        if summary.ecosystem_counts
        else str(summary.tool_counts.get("Claude Code", 0))
    )
    agents_stat = (
        f"{summary.ecosystem_counts.get('Autonomous AI Agents', 0):,}"
        if summary.ecosystem_counts
        else str(summary.agent_repos_count)
    )
    mcp_stat = (
        f"{summary.ecosystem_counts.get('Model Context Protocol (MCP)', 0):,}"
        if summary.ecosystem_counts
        else "Active"
    )

    html_content = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Git AI Tracer Dashboard — {target_display}</title>
  <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/semantic-ui@2.5.0/dist/semantic.min.css">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@400;600&display=swap" rel="stylesheet">
  <style>
    :root {{
      --bg-page: #f4f6f9;
      --text-primary: #1b1c1d;
      --text-secondary: #5c6470;
      --border-subtle: #e2e8f0;
      --card-shadow: 0 2px 10px rgba(15, 23, 42, 0.06);
      --code-font: 'JetBrains Mono', monospace;
    }}

    body.dark-theme {{
      --bg-page: #0d1117;
      --text-primary: #f0f6fc;
      --text-secondary: #8b949e;
      --border-subtle: #30363d;
      --card-shadow: 0 4px 16px rgba(0, 0, 0, 0.45);
      background-color: var(--bg-page) !important;
      color: var(--text-primary) !important;
    }}

    body {{
      font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
      background-color: var(--bg-page);
      color: var(--text-primary);
      min-height: 100vh;
      transition: background-color 0.25s ease, color 0.25s ease;
    }}

    .main-container {{
      max-width: 1280px;
      margin: 0 auto;
      padding: 1.5rem 1.25rem 3rem;
    }}

    .top-navbar {{
      border-radius: 0 !important;
      margin-bottom: 0 !important;
      border-left: none !important;
      border-right: none !important;
      border-top: none !important;
    }}

    body.dark-theme .top-navbar {{
      background-color: #161b22 !important;
      border-bottom: 1px solid #30363d !important;
    }}

    body.dark-theme .ui.segment.theme-surface,
    body.dark-theme .ui.card.theme-surface {{
      background-color: #161b22 !important;
      border-color: #30363d !important;
      color: #f0f6fc !important;
      box-shadow: var(--card-shadow) !important;
    }}

    body.dark-theme .ui.statistic > .value,
    body.dark-theme .ui.header {{
      color: #f0f6fc !important;
    }}

    body.dark-theme .ui.statistic > .label,
    body.dark-theme .meta-muted {{
      color: #8b949e !important;
    }}

    body.dark-theme .ui.form label {{
      color: #c9d1d9 !important;
    }}

    body.dark-theme .ui.input input,
    body.dark-theme .ui.selection.dropdown {{
      background-color: #0d1117 !important;
      border-color: #30363d !important;
      color: #f0f6fc !important;
    }}

    body.dark-theme .ui.selection.dropdown .menu {{
      background-color: #161b22 !important;
      border-color: #30363d !important;
    }}

    body.dark-theme .ui.selection.dropdown .menu > .item {{
      color: #e6edf3 !important;
      border-top-color: #21262d !important;
    }}

    body.dark-theme .ui.selection.dropdown .menu > .item:hover,
    body.dark-theme .ui.selection.dropdown .menu > .item.selected {{
      background-color: #1f2937 !important;
      color: #ffffff !important;
    }}

    body.dark-theme .ui.selection.dropdown .text,
    body.dark-theme .ui.selection.dropdown .default.text {{
      color: #e6edf3 !important;
    }}

    body.dark-theme .ui.table {{
      background-color: #161b22 !important;
      color: #e6edf3 !important;
      border-color: #30363d !important;
    }}

    body.dark-theme .ui.table thead th {{
      background-color: #0d1117 !important;
      color: #8b949e !important;
      border-bottom-color: #30363d !important;
    }}

    body.dark-theme .ui.table tbody td {{
      border-top-color: #21262d !important;
    }}

    body.dark-theme .ui.striped.table tbody tr:nth-child(2n) {{
      background-color: rgba(255, 255, 255, 0.02) !important;
    }}

    body.dark-theme .ui.selectable.table tbody tr:hover {{
      background-color: rgba(88, 166, 255, 0.08) !important;
    }}

    body.dark-theme .ui.basic.button {{
      color: #e6edf3 !important;
      box-shadow: 0 0 0 1px #30363d inset !important;
    }}

    body.dark-theme .ui.basic.button:hover {{
      background-color: #21262d !important;
      color: #ffffff !important;
    }}

    .repo-title-link {{
      font-family: var(--code-font);
      font-weight: 600;
      font-size: 1rem;
    }}

    body.dark-theme .repo-title-link {{
      color: #58a6ff !important;
    }}

    .census-chip {{
      cursor: pointer;
      margin-bottom: 0.45rem !important;
      transition: transform 0.15s ease;
    }}

    .census-chip:hover {{
      transform: translateY(-1px);
    }}

    .kpi-card {{
      border-radius: 10px !important;
      box-shadow: var(--card-shadow) !important;
    }}

    .kpi-card .content {{
      padding: 1.25rem !important;
    }}

    .repo-desc {{
      font-size: 0.85rem;
      margin-top: 0.3rem;
      line-height: 1.4;
      color: var(--text-secondary);
    }}

    .footer-segment {{
      margin-top: 2.5rem !important;
      padding: 1.5rem !important;
      border-radius: 10px !important;
    }}
  </style>
</head>
<body class="dark-theme">

  <!-- Semantic UI Top Navigation Menu -->
  <div class="ui inverted menu top-navbar" id="top-nav">
    <div class="ui container" style="max-width: 1280px !important; width: 100%; display: flex; flex-wrap: wrap; align-items: center;">
      <div class="header item" style="font-size: 1.15rem; font-weight: 700;">
        <i class="satellite dish blue icon"></i>
        Git AI Tracer
      </div>
      <div class="item">
        <span class="ui small teal label">
          <i class="globe icon"></i> {target_display}
        </span>
      </div>
      <div class="item">
        <span class="ui small label" id="last-scanned-label">
          <i class="clock outline icon"></i> {last_scanned} UTC
        </span>
      </div>
      <div class="right menu" style="display: flex; align-items: center;">
        <a class="item" href="https://github.com/jmreddy2106" target="_blank" rel="noopener">
          <i class="github icon"></i> Author: <strong style="margin-left: 4px;">jmreddy2106</strong>
        </a>
        <a class="item" href="https://github.com/jmreddy2106/git_ai_tracer" target="_blank" rel="noopener">
          <i class="code branch icon"></i> Repository
        </a>
        <div class="item">
          <button class="ui small icon labeled button" id="theme-toggle-btn" type="button" aria-label="Toggle dark and light theme">
            <i class="sun icon" id="theme-toggle-icon"></i>
            <span id="theme-toggle-text">Light Mode</span>
          </button>
        </div>
      </div>
    </div>
  </div>

  <div class="main-container">

    <!-- KPI Cards (Semantic UI Four Stackable Cards) -->
    <div class="ui four stackable cards" style="margin-bottom: 1.5rem;">
      <div class="ui card kpi-card theme-surface">
        <div class="content">
          <div class="ui small statistic" style="width: 100%;">
            <div class="value" style="color: #f59e0b !important;" id="stat-claude">{claude_stat}</div>
            <div class="label"><i class="terminal icon"></i> Claude Code Repos</div>
          </div>
          <div class="meta meta-muted" style="text-align: center; margin-top: 0.4rem;">Public GitHub Census</div>
        </div>
      </div>

      <div class="ui card kpi-card theme-surface">
        <div class="content">
          <div class="ui small statistic" style="width: 100%;">
            <div class="value" style="color: #a855f7 !important;" id="stat-agents">{agents_stat}</div>
            <div class="label"><i class="microchip icon"></i> Public AI Agents</div>
          </div>
          <div class="meta meta-muted" style="text-align: center; margin-top: 0.4rem;">Autonomous &amp; Multi-Agent</div>
        </div>
      </div>

      <div class="ui card kpi-card theme-surface">
        <div class="content">
          <div class="ui small statistic" style="width: 100%;">
            <div class="value" style="color: #22c55e !important;" id="stat-mcp">{mcp_stat}</div>
            <div class="label"><i class="plug icon"></i> MCP Servers</div>
          </div>
          <div class="meta meta-muted" style="text-align: center; margin-top: 0.4rem;">Model Context Protocol</div>
        </div>
      </div>

      <div class="ui card kpi-card theme-surface">
        <div class="content">
          <div class="ui small statistic" style="width: 100%;">
            <div class="value" style="color: #3b82f6 !important;" id="stat-total">{summary.total_repos_scanned}</div>
            <div class="label"><i class="database icon"></i> Indexed Sample</div>
          </div>
          <div class="meta meta-muted" style="text-align: center; margin-top: 0.4rem;">{summary.ai_adoption_rate}% Tool Adoption</div>
        </div>
      </div>
    </div>

    <!-- Global Ecosystem Census Chips -->
    <div class="ui segment theme-surface" id="census-section" style="display: none; margin-bottom: 1.5rem;">
      <div style="display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 0.5rem; margin-bottom: 0.75rem;">
        <h4 class="ui header" style="margin: 0;">
          <i class="chart bar blue icon"></i>
          <div class="content">
            Global Public GitHub Ecosystem Census
            <div class="sub header meta-muted">Click any technology label below to filter the repository table</div>
          </div>
        </h4>
      </div>
      <div id="census-labels"></div>
    </div>

    <!-- Advanced Semantic UI Filter Bar -->
    <div class="ui segment theme-surface" style="margin-bottom: 1.5rem;">
      <div class="ui form">
        <div class="fields" style="margin-bottom: 0.75rem;">
          <div class="six wide field">
            <label>Search Repositories</label>
            <div class="ui left icon input">
              <i class="search icon"></i>
              <input type="text" id="search-input" placeholder="Search name, owner, description, topic, tool...">
            </div>
          </div>

          <div class="three wide field">
            <label>AI Coding Tool</label>
            <select class="ui fluid search selection dropdown" id="filter-tool">
              <option value="all">All AI Tools</option>
              <option value="__any_tool__">Any Detected Tool</option>
              <option value="__no_tool__">No Tool Marker</option>
            </select>
          </div>

          <div class="three wide field">
            <label>Agent Framework / Type</label>
            <select class="ui fluid search selection dropdown" id="filter-framework">
              <option value="all">All Projects</option>
              <option value="__any_agent__">Any AI Agent</option>
              <option value="__non_agent__">Non-Agent Only</option>
            </select>
          </div>

          <div class="two wide field">
            <label>Language</label>
            <select class="ui fluid search selection dropdown" id="filter-language">
              <option value="all">All Languages</option>
            </select>
          </div>

          <div class="two wide field">
            <label>Sort By</label>
            <select class="ui fluid selection dropdown" id="sort-by">
              <option value="stars">Most Stars</option>
              <option value="forks">Most Forks</option>
              <option value="signals">Most AI Signals</option>
              <option value="recent">Recently Pushed</option>
              <option value="name">Name (A–Z)</option>
            </select>
          </div>
        </div>

        <div style="display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 0.75rem;">
          <div style="display: flex; align-items: center; flex-wrap: wrap; gap: 0.4rem;">
            <span class="meta-muted" style="font-size: 0.85rem; margin-right: 0.25rem;">Quick Views:</span>
            <button type="button" class="ui mini blue button quick-btn active" data-quick="all">All Repos</button>
            <button type="button" class="ui mini basic button quick-btn" data-quick="claude">Claude Code</button>
            <button type="button" class="ui mini basic button quick-btn" data-quick="cursor">Cursor</button>
            <button type="button" class="ui mini basic button quick-btn" data-quick="agents">AI Agents</button>
            <button type="button" class="ui mini basic button quick-btn" data-quick="mcp">MCP</button>
            <button type="button" class="ui mini basic button quick-btn" data-quick="langgraph">LangGraph</button>
          </div>

          <div style="display: flex; align-items: center; gap: 0.75rem;">
            <span class="ui small label" id="result-count-label">Showing 0 repositories</span>
            <button type="button" class="ui mini basic button" id="reset-filters-btn">
              <i class="undo icon"></i> Reset
            </button>
          </div>
        </div>
      </div>
    </div>

    <!-- Repositories Table -->
    <div class="ui segment theme-surface" style="padding: 0; overflow-x: auto;">
      <table class="ui celled striped selectable table" id="repos-table" style="border: none; margin: 0;">
        <thead>
          <tr>
            <th style="width: 36%;">Repository</th>
            <th style="width: 22%;">Detected AI Tools</th>
            <th style="width: 22%;">Agent Frameworks</th>
            <th style="width: 10%;">Stars / Forks</th>
            <th style="width: 10%;">Language</th>
          </tr>
        </thead>
        <tbody id="repos-table-body">
          <!-- Populated dynamically -->
        </tbody>
      </table>
    </div>

    <!-- Author & Deployment Footer -->
    <div class="ui segment theme-surface footer-segment">
      <div class="ui stackable grid">
        <div class="ten wide column">
          <h4 class="ui header" style="margin-bottom: 0.35rem;">
            <i class="user circle blue icon"></i>
            <div class="content">
              Authored &amp; Maintained by
              <a href="https://github.com/jmreddy2106" target="_blank" rel="noopener">jmreddy2106</a>
            </div>
          </h4>
          <p class="meta-muted" style="font-size: 0.88rem; margin: 0;">
            Powered by <strong>Git AI Tracer</strong> • Built with Semantic UI • Automated via GitHub Actions &amp; Pages
          </p>
        </div>
        <div class="six wide column" style="display: flex; align-items: center; justify-content: flex-end; gap: 0.5rem; flex-wrap: wrap;">
          <a class="ui mini basic button" href="https://github.com/jmreddy2106/git_ai_tracer" target="_blank" rel="noopener">
            <i class="github icon"></i> Source Code
          </a>
          <a class="ui mini basic button" href="https://github.com/jmreddy2106/git_ai_tracer/blob/main/AI_METRICS.md" target="_blank" rel="noopener">
            <i class="file alternate outline icon"></i> AI_METRICS.md
          </a>
          <a class="ui mini basic button" href="https://github.com/jmreddy2106/git_ai_tracer/actions" target="_blank" rel="noopener">
            <i class="sync icon"></i> Actions
          </a>
        </div>
      </div>
    </div>

  </div>

  <script src="https://cdn.jsdelivr.net/npm/jquery@3.7.1/dist/jquery.min.js"></script>
  <script src="https://cdn.jsdelivr.net/npm/semantic-ui@2.5.0/dist/semantic.min.js"></script>
  <script>
    const DATA = {summary_json};

    const $searchInput = $('#search-input');
    const $toolSelect = $('#filter-tool');
    const $frameworkSelect = $('#filter-framework');
    const $languageSelect = $('#filter-language');
    const $sortSelect = $('#sort-by');
    const $tbody = $('#repos-table-body');
    const $resultLabel = $('#result-count-label');

    // Theme Management (Dark / Light Mode)
    const THEME_KEY = 'git-ai-tracer-theme';
    function applyTheme(theme) {{
      const isDark = theme === 'dark';
      document.body.classList.toggle('dark-theme', isDark);

      const $nav = $('#top-nav');
      const $table = $('#repos-table');
      const $segments = $('.theme-surface');
      const $icon = $('#theme-toggle-icon');
      const $text = $('#theme-toggle-text');
      const $btn = $('#theme-toggle-btn');

      if (isDark) {{
        $nav.addClass('inverted');
        $table.addClass('inverted');
        $segments.addClass('inverted');
        $icon.removeClass('moon').addClass('sun');
        $text.text('Light Mode');
        $btn.removeClass('secondary').addClass('basic inverted');
      }} else {{
        $nav.removeClass('inverted');
        $table.removeClass('inverted');
        $segments.removeClass('inverted');
        $icon.removeClass('sun').addClass('moon');
        $text.text('Dark Mode');
        $btn.removeClass('basic inverted').addClass('secondary');
      }}
      localStorage.setItem(THEME_KEY, theme);
    }}

    $('#theme-toggle-btn').on('click', function () {{
      const isCurrentlyDark = document.body.classList.contains('dark-theme');
      applyTheme(isCurrentlyDark ? 'light' : 'dark');
    }});

    // Escape HTML to prevent XSS in repo metadata
    function escapeHtml(str) {{
      if (!str) return '';
      return String(str)
        .replace(/&/g, '&amp;')
        .replace(/</g, '&lt;')
        .replace(/>/g, '&gt;')
        .replace(/"/g, '&quot;')
        .replace(/'/g, '&#39;');
    }}

    function getToolLabelColor(name) {{
      const lower = name.toLowerCase();
      if (lower.includes('claude')) return 'orange';
      if (lower.includes('cursor')) return 'blue';
      if (lower.includes('copilot')) return 'green';
      if (lower.includes('aider')) return 'purple';
      if (lower.includes('cline') || lower.includes('roo')) return 'teal';
      if (lower.includes('windsurf')) return 'violet';
      if (lower.includes('devin')) return 'red';
      return 'grey';
    }}

    // Populate dynamic filter options from dataset
    function populateFilters() {{
      const toolsSet = new Set();
      const frameworksSet = new Set();
      const languagesSet = new Set();

      DATA.repositories.forEach(repo => {{
        (repo.detected_tools || []).forEach(t => toolsSet.add(t.tool_name));
        if (repo.agent_detection) {{
          (repo.agent_detection.frameworks || []).forEach(f => frameworksSet.add(f));
          (repo.agent_detection.categories || []).forEach(c => frameworksSet.add(c));
        }}
        if (repo.primary_language) {{
          languagesSet.add(repo.primary_language);
        }}
      }});

      Array.from(toolsSet).sort().forEach(tool => {{
        $toolSelect.append(`<option value="${{escapeHtml(tool)}}">${{escapeHtml(tool)}}</option>`);
      }});

      Array.from(frameworksSet).sort().forEach(fw => {{
        $frameworkSelect.append(`<option value="${{escapeHtml(fw)}}">${{escapeHtml(fw)}}</option>`);
      }});

      Array.from(languagesSet).sort().forEach(lang => {{
        $languageSelect.append(`<option value="${{escapeHtml(lang)}}">${{escapeHtml(lang)}}</option>`);
      }});

      $('.ui.dropdown').dropdown();
    }}

    // Render global census chips
    function renderCensusChips() {{
      const eco = DATA.ecosystem_counts || {{}};
      const entries = Object.entries(eco).sort((a, b) => b[1] - a[1]);
      if (entries.length === 0) return;

      $('#census-section').show();
      const $container = $('#census-labels');
      $container.empty();

      entries.forEach(([label, count]) => {{
        const lower = label.toLowerCase();
        let color = 'blue';
        if (lower.includes('claude')) color = 'orange';
        else if (lower.includes('agent') || lower.includes('crew') || lower.includes('autogen')) color = 'purple';
        else if (lower.includes('mcp')) color = 'green';
        else if (lower.includes('langgraph')) color = 'teal';

        const $chip = $(`<a class="ui ${{color}} label census-chip">${{escapeHtml(label)}}<div class="detail">${{count.toLocaleString()}}</div></a>`);
        $chip.on('click', function () {{
          $searchInput.val('');
          if (lower.includes('claude')) {{
            setQuickFilter('claude');
          }} else if (lower.includes('cursor')) {{
            setQuickFilter('cursor');
          }} else if (lower.includes('mcp')) {{
            setQuickFilter('mcp');
          }} else if (lower.includes('langgraph')) {{
            setQuickFilter('langgraph');
          }} else if (lower.includes('agent')) {{
            setQuickFilter('agents');
          }} else {{
            const keyword = label.split(' ')[0];
            $searchInput.val(keyword);
            renderRows();
          }}
        }});
        $container.append($chip);
      }});
    }}

    function setQuickFilter(mode) {{
      $('.quick-btn').removeClass('blue active').addClass('basic');
      $(`.quick-btn[data-quick="${{mode}}"]`).removeClass('basic').addClass('blue active');

      $toolSelect.dropdown('set selected', 'all');
      $frameworkSelect.dropdown('set selected', 'all');

      if (mode === 'claude') {{
        $toolSelect.dropdown('set selected', 'Claude Code');
      }} else if (mode === 'cursor') {{
        $toolSelect.dropdown('set selected', 'Cursor');
      }} else if (mode === 'agents') {{
        $frameworkSelect.dropdown('set selected', '__any_agent__');
      }} else if (mode === 'mcp') {{
        $frameworkSelect.dropdown('set selected', 'Model Context Protocol (MCP)');
      }} else if (mode === 'langgraph') {{
        $frameworkSelect.dropdown('set selected', 'LangGraph');
      }}
      renderRows();
    }}

    function renderRows() {{
      const query = ($searchInput.val() || '').toLowerCase().trim();
      const selectedTool = $toolSelect.val() || 'all';
      const selectedFramework = $frameworkSelect.val() || 'all';
      const selectedLang = $languageSelect.val() || 'all';
      const sortBy = $sortSelect.val() || 'stars';

      let filtered = DATA.repositories.filter(repo => {{
        const tools = repo.detected_tools || [];
        const frameworks = (repo.agent_detection && repo.agent_detection.frameworks) || [];
        const categories = (repo.agent_detection && repo.agent_detection.categories) || [];
        const isAgent = Boolean(repo.agent_detection && repo.agent_detection.is_agent_project);
        const topics = repo.topics || [];

        // AI Tool filter
        if (selectedTool === '__any_tool__' && tools.length === 0) return false;
        if (selectedTool === '__no_tool__' && tools.length > 0) return false;
        if (selectedTool !== 'all' && selectedTool !== '__any_tool__' && selectedTool !== '__no_tool__') {{
          if (!tools.some(t => t.tool_name === selectedTool)) return false;
        }}

        // Agent / Framework filter
        if (selectedFramework === '__any_agent__' && !isAgent) return false;
        if (selectedFramework === '__non_agent__' && isAgent) return false;
        if (selectedFramework !== 'all' && selectedFramework !== '__any_agent__' && selectedFramework !== '__non_agent__') {{
          const matchesFw = frameworks.includes(selectedFramework);
          const matchesCat = categories.includes(selectedFramework);
          if (!matchesFw && !matchesCat) return false;
        }}

        // Language filter
        if (selectedLang !== 'all' && repo.primary_language !== selectedLang) return false;

        // Free-text search
        if (query) {{
          const hay = [
            repo.name,
            repo.full_name,
            repo.description || '',
            repo.primary_language || '',
            ...topics,
            ...tools.map(t => t.tool_name),
            ...frameworks,
            ...categories
          ].join(' ').toLowerCase();
          if (!hay.includes(query)) return false;
        }}

        return true;
      }});

      // Sorting
      filtered.sort((a, b) => {{
        if (sortBy === 'stars') return (b.stars || 0) - (a.stars || 0);
        if (sortBy === 'forks') return (b.forks || 0) - (a.forks || 0);
        if (sortBy === 'signals') {{
          const aCount = (a.detected_tools || []).length + ((a.agent_detection && a.agent_detection.frameworks) || []).length;
          const bCount = (b.detected_tools || []).length + ((b.agent_detection && b.agent_detection.frameworks) || []).length;
          return bCount - aCount || (b.stars || 0) - (a.stars || 0);
        }}
        if (sortBy === 'recent') return (b.pushed_at || '').localeCompare(a.pushed_at || '');
        if (sortBy === 'name') return (a.name || '').localeCompare(b.name || '');
        return 0;
      }});

      $resultLabel.text(`Showing ${{filtered.length}} of ${{DATA.repositories.length}} repositories`);
      $tbody.empty();

      if (filtered.length === 0) {{
        $tbody.append(`
          <tr>
            <td colspan="5" class="center aligned" style="padding: 2.5rem;">
              <i class="search icon"></i> No matching repositories found. Try resetting your filters.
            </td>
          </tr>
        `);
        return;
      }}

      filtered.forEach(repo => {{
        const tools = repo.detected_tools || [];
        const toolTags = tools.length > 0
          ? tools.map(t => `<span class="ui tiny ${{getToolLabelColor(t.tool_name)}} label" style="margin: 2px;">${{escapeHtml(t.tool_name)}}</span>`).join('')
          : '<span class="meta-muted">—</span>';

        let agentTags = '<span class="meta-muted">—</span>';
        if (repo.agent_detection && repo.agent_detection.is_agent_project) {{
          const frameworks = repo.agent_detection.frameworks || [];
          const categories = repo.agent_detection.categories || [];
          if (frameworks.length > 0) {{
            agentTags = frameworks.map(f => `<span class="ui tiny pink label" style="margin: 2px;"><i class="microchip icon"></i>${{escapeHtml(f)}}</span>`).join('');
          }} else if (categories.length > 0) {{
            agentTags = categories.map(c => `<span class="ui tiny purple label" style="margin: 2px;"><i class="cogs icon"></i>${{escapeHtml(c)}}</span>`).join('');
          }} else {{
            agentTags = '<span class="ui tiny purple label">Agent</span>';
          }}
        }}

        const desc = repo.description
          ? `<div class="repo-desc">${{escapeHtml(repo.description.slice(0, 120))}}${{repo.description.length > 120 ? '...' : ''}}</div>`
          : '';

        const langBadge = repo.primary_language
          ? `<span class="ui tiny basic label">${{escapeHtml(repo.primary_language)}}</span>`
          : '<span class="meta-muted">—</span>';

        const rowHtml = `
          <tr>
            <td>
              <a href="${{escapeHtml(repo.html_url)}}" target="_blank" rel="noopener" class="repo-title-link">
                <i class="book icon"></i>${{escapeHtml(repo.full_name || repo.name)}}
              </a>
              ${{desc}}
            </td>
            <td>${{toolTags}}</td>
            <td>${{agentTags}}</td>
            <td>
              <span class="ui tiny label"><i class="star yellow icon"></i>${{(repo.stars || 0).toLocaleString()}}</span>
              <span class="ui tiny label"><i class="fork icon"></i>${{(repo.forks || 0).toLocaleString()}}</span>
            </td>
            <td>${{langBadge}}</td>
          </tr>
        `;
        $tbody.append(rowHtml);
      }});
    }}

    // Bind events
    $(document).ready(function () {{
      const savedTheme = localStorage.getItem(THEME_KEY) ||
        (window.matchMedia && window.matchMedia('(prefers-color-scheme: light)').matches ? 'light' : 'dark');

      populateFilters();
      renderCensusChips();
      applyTheme(savedTheme);
      renderRows();

      $searchInput.on('input', renderRows);
      $toolSelect.on('change', renderRows);
      $frameworkSelect.on('change', renderRows);
      $languageSelect.on('change', renderRows);
      $sortSelect.on('change', renderRows);

      $('.quick-btn').on('click', function () {{
        setQuickFilter($(this).attr('data-quick'));
      }});

      $('#reset-filters-btn').on('click', function () {{
        $searchInput.val('');
        $toolSelect.dropdown('set selected', 'all');
        $frameworkSelect.dropdown('set selected', 'all');
        $languageSelect.dropdown('set selected', 'all');
        $sortSelect.dropdown('set selected', 'stars');
        $('.quick-btn').removeClass('blue active').addClass('basic');
        $('.quick-btn[data-quick="all"]').removeClass('basic').addClass('blue active');
        renderRows();
      }});
    }});
  </script>
</body>
</html>
"""
    out.write_text(html_content, encoding="utf-8")
    return html_content
