// ============================================================
// sidebar.js — Renders the shared sidebar navigation
// ============================================================

function renderSidebar(activePage) {
  const sidebarHTML = `
    <aside class="sidebar">
      <div class="sidebar-logo">
        <div class="sidebar-logo-icon">📚</div>
        <div class="sidebar-logo-text">StudyTrack</div>
      </div>

      <nav>
        <a class="nav-item" data-page="dashboard" href="dashboard.html">
          <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
            <rect x="3" y="3" width="7" height="7" rx="1"/>
            <rect x="14" y="3" width="7" height="7" rx="1"/>
            <rect x="3" y="14" width="7" height="7" rx="1"/>
            <rect x="14" y="14" width="7" height="7" rx="1"/>
          </svg>
          Дашборд
        </a>
        <a class="nav-item" data-page="subjects" href="subjects.html">
          <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
            <path d="M2 3h6a4 4 0 0 1 4 4v14a3 3 0 0 0-3-3H2z"/>
            <path d="M22 3h-6a4 4 0 0 0-4 4v14a3 3 0 0 1 3-3h7z"/>
          </svg>
          Предметы
        </a>
      </nav>

      <div class="sidebar-footer" id="sidebar-user">
        <div class="user-info">
          <div class="user-avatar"></div>
          <div>
            <div class="user-name"></div>
            <div class="user-email"></div>
          </div>
        </div>
        <button class="logout-btn">
          <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
            <path d="M9 21H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h4"/>
            <polyline points="16,17 21,12 16,7"/>
            <line x1="21" y1="12" x2="9" y2="12"/>
          </svg>
          Выйти
        </button>
      </div>
    </aside>
  `;

  // Insert before first child of body (or append)
  document.body.insertAdjacentHTML('afterbegin', sidebarHTML);

  // Set active nav item
  setActiveNav(activePage);

  // Render user info
  const user = getSession();
  renderSidebarUser(user);
}
