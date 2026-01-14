document.addEventListener('DOMContentLoaded', function () {
  // entrance: add fade-in to main
  const main = document.querySelector('main');
  if (main) main.classList.add('fade-in');

  // animate numeric counters with duration
  const counters = document.querySelectorAll('.count');
  counters.forEach((el) => {
    const target = Number(el.dataset.target) || 0;
    const duration = 900; // ms
    let start = 0;
    const stepTime = Math.max(16, Math.floor(duration / (target || 1)));
    const step = () => {
      start += Math.ceil(target / (duration / stepTime));
      if (start >= target) {
        el.textContent = target;
      } else {
        el.textContent = start;
        requestAnimationFrame(step);
      }
    };
    // small delay so staggered CSS is visible
    setTimeout(step, 120);
  });

  // utility: show notification
  window.notify = function (message, timeout = 3000) {
    const n = document.createElement('div');
    n.className = 'notify';
    n.textContent = message;
    document.body.appendChild(n);
    setTimeout(() => n.classList.add('visible'), 50);
    setTimeout(() => {
      n.classList.add('hide');
      setTimeout(() => n.remove(), 450);
    }, timeout);
  };
});
