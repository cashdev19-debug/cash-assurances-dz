let menuOpen = false;
function toggleMenu() {
  menuOpen = !menuOpen;
  const menu = document.getElementById('mobileMenu');
  const bar1 = document.getElementById('bar1');
  const bar2 = document.getElementById('bar2');
  const bar3 = document.getElementById('bar3');
  const btn = document.querySelector('[aria-controls="mobileMenu"]');
  if (menu) {
    menu.classList.toggle('hidden', !menuOpen);
    menu.classList.toggle('flex', menuOpen);
    if (!menuOpen) menu.scrollTop = 0;
  }
  document.body.style.overflow = menuOpen ? 'hidden' : '';
  if (btn) btn.setAttribute('aria-expanded', String(menuOpen));
  if (bar1) bar1.style.transform = menuOpen ? 'translateY(8px) rotate(45deg)' : '';
  if (bar2) bar2.style.opacity = menuOpen ? '0' : '1';
  if (bar3) bar3.style.transform = menuOpen ? 'translateY(-8px) rotate(-45deg)' : '';
}
function toggleDropdown(dropdownId, chevronId) {
  const dropdown = document.getElementById(dropdownId);
  const chevron = document.getElementById(chevronId);
  if (!dropdown) return;
  const isHidden = dropdown.classList.contains('hidden');
  dropdown.classList.toggle('hidden', !isHidden);
  dropdown.classList.toggle('flex', isHidden);
  if (chevron) chevron.style.transform = isHidden ? 'rotate(180deg)' : '';
}