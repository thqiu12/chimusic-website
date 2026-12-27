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

/* 记下访客是从哪里来的：进站前的网站、进站的第一页、点进咨询页之前看的那一页。
   只存在这个浏览器标签页里（sessionStorage），提交表单时一并带上，方便知道哪些页面带来咨询。 */
var CM = (function () {
  var s = null;
  try { s = window.sessionStorage; s.getItem("cm"); } catch (x) { s = null; }
  var get = function (k) { try { return s ? s.getItem(k) || "" : ""; } catch (x) { return ""; } };
  var set = function (k, v) { try { if (s) s.setItem(k, v); } catch (x) {} };
  var here = location.pathname;
  if (!get("cm_first")) {
    set("cm_first", here);
    var host = "";
    try { host = document.referrer ? new URL(document.referrer).hostname : ""; } catch (x) {}
    if (host && host !== location.hostname) set("cm_ref", host);
  }
  var last = get("cm_last");
  if (last && last !== here) set("cm_prev", last);
  set("cm_last", here);
  return { first: get("cm_first"), ref: get("cm_ref"), prev: get("cm_prev"), here: here };
})();
function trail() {
  var t = CM.here;
  if (CM.prev) t += " \u2190 " + CM.prev;
  if (CM.first && CM.first !== CM.here && CM.first !== CM.prev) t += " | \u5165\u53e3 " + CM.first;
  if (CM.ref) t += " | \u6765\u81ea " + CM.ref;
  return t.slice(0, 200);
}

/* 匿名计数 → CRM（和 www.chinichi.com 主站同一套）：点电话、咨询表单看到 / 开始填 / 填好哪一项 / 提交。
   只记动作和页面，不记填写内容和访客信息；只在正式站记，确认用网址和本机不记。 */
function cmEv(kind, target) {
  if (location.hostname !== "www.chinichi.com") return;
  try {
    fetch("https://chinichi-os.com/api/public/web-event", { method: "POST", mode: "no-cors", keepalive: true, headers: { "Content-Type": "text/plain" },
      body: JSON.stringify({ site: "chimusic", kind: kind, target: target || undefined, path: location.pathname }) }).catch(function () {});
  } catch (x) {}
}
document.addEventListener("click", function (e) {
  var a = e.target.closest && e.target.closest('a[href^="tel:"]');
  if (a) cmEv("tel", a.getAttribute("href").slice(4));
});

/* 咨询表单：提交到 CRM。只有接口明确返回成功才显示「已收到」。 */
(function () {
  var form = document.querySelector("form.lead");
  if (!form) return;
  var ms = function () { return window.performance && performance.now ? performance.now() : Date.now(); };
  var started = Date.now(), m0 = ms();
  var status = form.querySelector(".status");
  var button = form.querySelector("button[type=submit]");
  function say(key, bad) {
    status.textContent = status.dataset[key] || "";
    status.className = "status" + (bad ? " bad" : "");
  }
  /* 一次性凭证：开始填时向 CRM 领一张，提交时带上；CRM 靠它区分真表单和脚本灌进来的假咨询，没带的要人工核实、不自动分配。
     领不到也照样提交。超过 6 小时或用过就重新领，最多等 4 秒（和 www.chinichi.com 的 lead.js 同一套） */
  var tk = null, tkAt = 0;
  function ticket() {
    if (tk && ms() - tkAt < 216e5) return tk;
    tkAt = ms();
    var got = fetch(form.dataset.endpoint + "/ticket").then(function (r) { return r.ok ? r.json() : {}; }).then(function (j) { return j.t || ""; }).catch(function () { return ""; });
    return (tk = Promise.race([got, new Promise(function (ok) { setTimeout(function () { ok(""); }, 4000); })]).then(function (t) { if (!t) tk = null; return t; }));
  }
  /* 看到表单：访客动过手（手指、滚轮、键盘、点击；爬虫的脚本滚动不算）之后，表单露出两成并停留满 1 秒 */
  var acts = ["wheel", "pointerdown", "touchstart", "keydown"];
  function acted(e) {
    if (!e.isTrusted || navigator.webdriver) return;
    acts.forEach(function (t) { window.removeEventListener(t, acted, true); });
    if (!window.IntersectionObserver) return;
    var tm, io = new IntersectionObserver(function (es) {
      clearTimeout(tm);
      if (es[es.length - 1].isIntersecting) tm = setTimeout(function () { io.disconnect(); cmEv("form_view"); }, 1000);
    }, { threshold: 0.2 });
    io.observe(form);
  }
  acts.forEach(function (t) { window.addEventListener(t, acted, { capture: true, passive: true }); });
  var begun = false, FF = ["role", "name", "wechat", "phone", "consent"], sent = {};
  form.addEventListener("focusin", function () { ticket(); if (!begun) { begun = true; cmEv("form_start"); } });
  /* 填好了哪一项：每项记一次，只记项名 */
  form.addEventListener("change", function (e) {
    if (!e.isTrusted || FF.indexOf(e.target.name) < 0) return;
    FF.forEach(function (n) {
      var el = form.elements[n];
      if (sent[n] || !(n === "consent" ? el.checked : String(el.value || "").trim())) return;
      sent[n] = 1; cmEv("form_field", n);
    });
  });
  var bad = {};
  function stop(key, n, el) { say(key, true); el.focus(); if (!bad[n]) { bad[n] = 1; cmEv("form_invalid", n); } }
  form.addEventListener("submit", function (e) {
    e.preventDefault();
    var f = form.elements;
    var name = f.name.value.trim(), wechat = f.wechat.value.normalize("NFKC").replace(/\s+/g, ""), phone = f.phone.value.trim();
    if (!f.role.value) return stop("needRole", "role", form.querySelector("input[name=role]"));
    if (!name) return stop("needName", "name", f.name);
    if (!wechat) return stop("needContact", "wechat", f.wechat);
    /* 常有人填昵称，老师搜不到 */
    if (!/^[A-Za-z0-9_\-+.@]{5,40}$/.test(wechat)) return stop("needWechatId", "wechat", f.wechat);
    if (!f.consent.checked) return stop("needConsent", "consent", f.consent);
    /* 填写人（student / parent）单独发给 CRM，那边有专门一栏 */
    var role = f.role.value || "", message = f.message.value.trim();
    var body = {
      site: form.dataset.site, lang: form.dataset.lang, page: trail(),
      name: name, wechat: wechat, phone: phone, interest: f.interest.value, location: f.location.value,
      message: message, role: role, consent: true, hp: f.hp.value,
      ts: ms() - m0 < 2000 ? started : undefined  /* CRM 用自己的时钟减 ts，不到 2 秒当机器人悄悄丢掉；访客电脑时钟快几分钟也会中招，所以满 2 秒就不带 */
    };
    button.disabled = true;
    say("sending");
    ticket().then(function (t) {
      tk = null; if (t) body.ticket = t;
      return fetch(form.dataset.endpoint, { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify(body) });
    })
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
        cmEv("form_submit");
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
        cmEv("form_error", err && err.status ? String(err.status) : "net");
        if (err && err.say) status.textContent = err.say;
      });
  });
})();

/* 视频：首屏在页面加载完后才取，其余滚到才取；系统设了减少动态效果或省流量就不播 */
(function(){
  var rm=window.matchMedia&&matchMedia('(prefers-reduced-motion:reduce)').matches,sd=navigator.connection&&navigator.connection.saveData;
  if(rm||sd)return;
  var h=document.querySelector('video.hv');
  if(h){var go=function(){h.src=innerWidth<=760?h.dataset.srcM:h.dataset.src;h.addEventListener('playing',function(){h.classList.add('on')},{once:true});var p=h.play();if(p&&p.catch)p.catch(function(){})};
    if(document.readyState==='complete')setTimeout(go,300);else addEventListener('load',function(){setTimeout(go,300)})}
  if(!('IntersectionObserver' in window))return;
  var io=new IntersectionObserver(function(es){es.forEach(function(e){var v=e.target;if(e.isIntersecting){if(!v.getAttribute('src'))v.src=v.dataset.src;var p=v.play();if(p&&p.catch)p.catch(function(){})}else v.pause()})},{threshold:.3});
  Array.prototype.forEach.call(document.querySelectorAll('video.av'),function(v){io.observe(v)});
})();
