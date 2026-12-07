(function () {
  const grid = document.getElementById('qr-grid');
  if (!grid) return;

  // Build 100 QR items
  const fragment = document.createDocumentFragment();

  for (let i = 1; i <= 100; i++) {
    const num = String(i).padStart(3, '0');

    const a = document.createElement('a');
    a.className = 'qr-item';
    a.href = `pdfs/${num}.pdf`;
    a.target = '_blank';
    a.rel = 'noopener';
    a.title = `Bách Bốc số ${num}`;
    a.setAttribute('aria-label', `Xem phiếu số ${num}`);

    const img = document.createElement('img');
    img.className = 'qr-img';
    img.src = `qrcodes/${num}.png`;
    img.alt = `QR ${num}`;
    img.loading = 'lazy';
    img.width = 72;
    img.height = 72;

    const label = document.createElement('span');
    label.className = 'qr-label';
    label.textContent = num;

    a.appendChild(img);
    a.appendChild(label);
    fragment.appendChild(a);
  }

  grid.appendChild(fragment);
})();
