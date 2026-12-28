import { boshla } from './ui/lab.ts';
const ildiz = document.getElementById('lab11');
if (ildiz) {
  // Laboratoriya ekranga yaqinlashganda ishga tushadi: sahifaning o‘zi tez ochiladi
  const och = () => { void boshla(ildiz); };
  if (location.hash === '#model3d' || !('IntersectionObserver' in window)) och(); else { const o = new IntersectionObserver(e => { if (e.some(x => x.isIntersecting)) { o.disconnect(); och(); } }, { rootMargin: '900px' }); o.observe(ildiz); }
}
