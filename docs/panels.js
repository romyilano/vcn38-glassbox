/* VCN #38 Glass Box — inject AI manga panel images */
(function () {
  document.querySelectorAll('[data-ai-panel]').forEach(function (scene) {
    var id = scene.dataset.aiPanel;
    var img = document.createElement('img');
    img.src = 'images/panels/' + id + '.jpg';
    img.className = 'panel-ai-img';
    img.alt = id.replace(/-/g, ' ');
    img.loading = 'lazy';
    scene.prepend(img);
    scene.classList.add('has-ai');
  });
})();
