import { kitLab } from './kit/lab.ts';
import { ifoda } from './kit/hisob.ts';
declare global { interface Window { F9KIT?: unknown } }
window.F9KIT = { ifoda }; // avtomatik sinovlar uchun
const ildiz = document.getElementById('labkit'), D = window.F9LB;
if (ildiz && D) { const och = () => { void kitLab(ildiz, D); }; if (location.hash === '#model3d' || !('IntersectionObserver' in window)) och(); else { const o = new IntersectionObserver(e => { if (e.some(x => x.isIntersecting)) { o.disconnect(); och(); } }, { rootMargin: '600px' }); o.observe(ildiz); } }
