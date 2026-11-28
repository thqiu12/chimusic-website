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

/* 咨询表单：提交到 CRM。只有接口明确返回成功才显示「已收到」。 */
(function () {
  var form = document.querySelector("form.lead");
  if (!form) return;
  var started = Date.now();
  var status = form.querySelector(".status");
  var button = form.querySelector("button[type=submit]");
  function say(key, bad) {
    status.textContent = status.dataset[key] || "";
    status.className = "status" + (bad ? " bad" : "");
  }
  form.addEventListener("submit", function (e) {
    e.preventDefault();
    var f = form.elements;
    var name = f.name.value.trim(), wechat = f.wechat.value.trim(), phone = f.phone.value.trim();
    if (!name) { say("needName", true); f.name.focus(); return; }
    if (!wechat && !phone) { say("needContact", true); f.wechat.focus(); return; }
    if (!f.consent.checked) { say("needConsent", true); f.consent.focus(); return; }
    var body = {
      site: form.dataset.site, lang: form.dataset.lang, page: location.pathname,
      name: name, wechat: wechat, phone: phone, interest: f.interest.value, location: f.location.value,
      message: f.message.value.trim(), consent: true, hp: f.hp.value, ts: started
    };
    button.disabled = true;
    say("sending");
    fetch(form.dataset.endpoint, { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify(body) })
      .then(function (r) {
        return r.text().then(function (t) {
          var d = {};
          try { d = t ? JSON.parse(t) : {}; } catch (x) {}
          /* 400 / 429 时接口会给一句可以直接给访客看的话 */
          if (!r.ok) throw { status: r.status, say: (r.status === 400 || r.status === 429) && d.error };
          return d;
        });
      })
      .then(function (d) {
        if (!d || d.ok !== true) throw {};
        var done = document.createElement("p");
        done.className = "status done";
        done.setAttribute("role", "status");
        done.textContent = status.dataset.ok;
        form.replaceWith(done);
        done.setAttribute("tabindex", "-1");
        done.focus();
      })
      .catch(function (err) {
        button.disabled = false;
        say("fail", true);
        if (err && err.say) status.textContent = err.say;
      });
  });
})();
