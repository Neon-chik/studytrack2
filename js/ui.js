// ============================================================
// ui.js — Shared UI utilities for StudyTrack
// ============================================================

// ── Toast notifications ──
function showToast(message, type = 'info') {
  let container = document.getElementById('toast-container');
  if (!container) {
    container = document.createElement('div');
    container.id = 'toast-container';
    document.body.appendChild(container);
  }
  const icons = { success: '✓', error: '✕', info: 'ℹ' };
  const toast = document.createElement('div');
  toast.className = `toast ${type}`;
  toast.innerHTML = `<span>${icons[type] || icons.info}</span><span>${message}</span>`;
  container.appendChild(toast);
  setTimeout(() => {
    toast.style.opacity = '0';
    toast.style.transform = 'translateX(20px)';
    toast.style.transition = 'all 0.3s';
    setTimeout(() => toast.remove(), 300);
  }, 3000);
}

// ── Modal helpers ──
function openModal(id) {
  document.getElementById(id)?.classList.add('open');
}
function closeModal(id) {
  document.getElementById(id)?.classList.remove('open');
}
function setupModalClose(id) {
  const overlay = document.getElementById(id);
  if (!overlay) return;
  // Close on overlay click
  overlay.addEventListener('click', (e) => {
    if (e.target === overlay) closeModal(id);
  });
  // Close button
  overlay.querySelectorAll('[data-close-modal]').forEach(btn => {
    btn.addEventListener('click', () => closeModal(id));
  });
}

// ── Form validation ──
function validateField(input, errorEl, rule) {
  const err = rule(input.value.trim());
  if (err) {
    input.style.borderColor = 'var(--danger)';
    errorEl.textContent = err;
    errorEl.style.display = 'block';
    return false;
  }
  input.style.borderColor = '';
  errorEl.style.display = 'none';
  return true;
}

// ── Sidebar active nav ──
function setActiveNav(pageName) {
  document.querySelectorAll('.nav-item').forEach(item => {
    item.classList.toggle('active', item.dataset.page === pageName);
  });
}

// ── Sidebar user info ──
function renderSidebarUser(user) {
  const el = document.getElementById('sidebar-user');
  if (!el || !user) return;
  const initials = user.name.split(' ').map(w => w[0]).join('').toUpperCase().slice(0, 2);
  el.querySelector('.user-avatar').textContent = initials;
  el.querySelector('.user-name').textContent = user.name;
  el.querySelector('.user-email').textContent = user.email;
  el.querySelector('.logout-btn').addEventListener('click', () => {
    logout();
    window.location.href = '../pages/login.html';
  });
}

// ── Subject color palette ──
const SUBJECT_COLORS = [
  '#4f8ef7', '#7c5cfc', '#3ecf8e', '#f5a623',
  '#f56565', '#ed64a6', '#38b2ac', '#667eea',
  '#fc8181', '#68d391'
];

const SUBJECT_EMOJIS = [
  '📚', '🔬', '📐', '🎨', '💻', '🌍', '📊',
  '🧪', '📝', '🎵', '⚽', '🏛️', '🔭', '🧬',
];

function renderColorPicker(containerId, selectedColor, onChange) {
  const el = document.getElementById(containerId);
  if (!el) return;
  el.innerHTML = SUBJECT_COLORS.map(c =>
    `<div class="color-dot${c === selectedColor ? ' selected' : ''}"
          style="background:${c}"
          data-color="${c}"></div>`
  ).join('');
  el.addEventListener('click', e => {
    const dot = e.target.closest('.color-dot');
    if (!dot) return;
    el.querySelectorAll('.color-dot').forEach(d => d.classList.remove('selected'));
    dot.classList.add('selected');
    onChange(dot.dataset.color);
  });
}

function renderEmojiPicker(containerId, selectedEmoji, onChange) {
  const el = document.getElementById(containerId);
  if (!el) return;
  el.innerHTML = SUBJECT_EMOJIS.map(em =>
    `<div class="emoji-opt${em === selectedEmoji ? ' selected' : ''}"
          data-emoji="${em}">${em}</div>`
  ).join('');
  el.addEventListener('click', e => {
    const opt = e.target.closest('.emoji-opt');
    if (!opt) return;
    el.querySelectorAll('.emoji-opt').forEach(o => o.classList.remove('selected'));
    opt.classList.add('selected');
    onChange(opt.dataset.emoji);
  });
}

// ── Time greeting ──
function getGreeting() {
  const h = new Date().getHours();
  if (h < 6)  return 'Доброй ночи';
  if (h < 12) return 'Доброе утро';
  if (h < 18) return 'Добрый день';
  return 'Добрый вечер';
}

// ── Format date ──
function formatDate(ts) {
  return new Date(ts).toLocaleDateString('ru-RU', { day: 'numeric', month: 'long', year: 'numeric' });
}
