const themeButton = document.querySelector('#theme');
const systemTheme = matchMedia('(prefers-color-scheme: dark)');
function theme() {
  let chosen;
  try { chosen = localStorage.getItem('extra-demo-theme'); } catch {}
  document.documentElement.dataset.theme = chosen || (systemTheme.matches ? 'dark' : 'light');
}
theme();
systemTheme.addEventListener('change', theme);
themeButton.addEventListener('click', () => {
  const next = document.documentElement.dataset.theme === 'dark' ? 'light' : 'dark';
  document.documentElement.dataset.theme = next;
  try { localStorage.setItem('extra-demo-theme', next); } catch {}
});
document.querySelector('#search')?.addEventListener('input', event => {
  const value = event.target.value.trim().toLocaleLowerCase();
  for (const card of document.querySelectorAll('.story')) card.hidden = !card.dataset.search.toLocaleLowerCase().includes(value);
  document.querySelector('#empty').hidden = Boolean(document.querySelector('.story:not([hidden])'));
});
let fadeTimer, removeTimer;
document.addEventListener('copy', () => {
  const selection = getSelection();
  const article = document.querySelector('.prose');
  if (!article || !selection.rangeCount || selection.isCollapsed || !selection.getRangeAt(0).intersectsNode(article)) return;
  clearTimeout(fadeTimer);
  clearTimeout(removeTimer);
  let toast = document.querySelector('.notice');
  if (!toast) {
    toast = document.createElement('div');
    toast.setAttribute('role', 'status');
    toast.className = 'notice';
    document.body.append(toast);
  }
  toast.textContent = '复制成功，复制和转载请标注本文地址';
  toast.classList.remove('leaving');
  fadeTimer = setTimeout(() => toast.classList.add('leaving'), 2800);
  removeTimer = setTimeout(() => toast.remove(), 3000);
});
