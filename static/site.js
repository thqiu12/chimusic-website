/* 点「在本页显示地图」才加载 Google 地图，平时不向 Google 发请求 */
document.addEventListener("click", function (e) {
  var b = e.target.closest("button[data-map]");
  if (!b) return;
  var f = document.createElement("iframe");
  f.src = b.dataset.map;
  f.title = b.dataset.title;
  f.allowFullscreen = true;
  f.referrerPolicy = "no-referrer-when-downgrade";
  b.replaceWith(f);
});
