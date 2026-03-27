

const DB = {
  USERS:    'st_users',
  SESSION:  'st_session',
  SUBJECTS: 'st_subjects',
};

// ── Users ──
function getUsers() {
  return JSON.parse(localStorage.getItem(DB.USERS) || '[]');
}
function saveUsers(users) {
  localStorage.setItem(DB.USERS, JSON.stringify(users));
}
function getUserByEmail(email) {
  return getUsers().find(u => u.email === email);
}
function registerUser(name, email, password) {
  if (getUserByEmail(email)) return { ok: false, msg: 'Пользователь с таким email уже существует' };
  const user = { id: crypto.randomUUID(), name, email, password, createdAt: Date.now() };
  const users = getUsers();
  users.push(user);
  saveUsers(users);
  return { ok: true, user };
}
function loginUser(email, password) {
  const user = getUserByEmail(email);
  if (!user) return { ok: false, msg: 'Пользователь не найден' };
  if (user.password !== password) return { ok: false, msg: 'Неверный пароль' };
  localStorage.setItem(DB.SESSION, JSON.stringify(user));
  return { ok: true, user };
}
function getSession() {
  return JSON.parse(localStorage.getItem(DB.SESSION) || 'null');
}
function logout() {
  localStorage.removeItem(DB.SESSION);
}
function requireAuth() {
  const user = getSession();
  if (!user) { window.location.href = '../pages/login.html'; return null; }
  return user;
}

// ── Subjects ──
function getSubjects(userId) {
  const all = JSON.parse(localStorage.getItem(DB.SUBJECTS) || '{}');
  return all[userId] || [];
}
function saveSubjects(userId, subjects) {
  const all = JSON.parse(localStorage.getItem(DB.SUBJECTS) || '{}');
  all[userId] = subjects;
  localStorage.setItem(DB.SUBJECTS, JSON.stringify(all));
}
function addSubject(userId, subject) {
  const subjects = getSubjects(userId);
  const newSubject = { id: crypto.randomUUID(), ...subject, createdAt: Date.now() };
  subjects.push(newSubject);
  saveSubjects(userId, subjects);
  return newSubject;
}
function updateSubject(userId, id, data) {
  const subjects = getSubjects(userId);
  const idx = subjects.findIndex(s => s.id === id);
  if (idx === -1) return null;
  subjects[idx] = { ...subjects[idx], ...data };
  saveSubjects(userId, subjects);
  return subjects[idx];
}
function deleteSubject(userId, id) {
  const subjects = getSubjects(userId).filter(s => s.id !== id);
  saveSubjects(userId, subjects);
}
function getSubjectById(userId, id) {
  return getSubjects(userId).find(s => s.id === id);
}
