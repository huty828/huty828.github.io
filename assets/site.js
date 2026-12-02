/* 目录页增强：按名称筛选当前目录的条目。没有 JS 时页面功能不受影响。 */
(() => {
  const input = document.getElementById('filter');
  const list = document.getElementById('list');
  if (!input || !list) return;

  const rows = Array.from(list.querySelectorAll('.entry'));
  const count = document.getElementById('count');
  const empty = document.getElementById('empty');
  const total = rows.length;

  const update = () => {
    const q = input.value.trim().toLowerCase();
    let shown = 0;
    for (const row of rows) {
      const hit = !q || (row.dataset.name || '').toLowerCase().includes(q);
      row.hidden = !hit;
      if (hit) shown += 1;
    }
    if (count) {
      count.textContent = q ? `匹配 ${shown} / ${total} 项` : `共 ${total} 项`;
    }
    if (empty) empty.hidden = shown !== 0;
  };

  input.addEventListener('input', update);
  input.addEventListener('keydown', (e) => {
    if (e.key === 'Escape') {
      input.value = '';
      update();
    }
  });

  document.addEventListener('keydown', (e) => {
    if (e.key === '/' && document.activeElement !== input && !e.ctrlKey && !e.metaKey && !e.altKey) {
      e.preventDefault();
      input.focus();
      input.select();
    }
  });
})();
