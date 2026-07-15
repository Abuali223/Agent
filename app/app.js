/**
 * Strike Team Mission Board
 * Vanilla JS, hech qanday bog'liqliksiz. Ma'lumot localStorage'da saqlanadi,
 * shuning uchun sahifani yangilaganda vazifalar yo'qolmaydi.
 */
(function () {
  "use strict";

  var STORAGE_KEY = "strike-team-tasks";

  // Rol -> emoji (badge uchun). Noma'lum rol kelsa, xavfsiz zaxira ishlatiladi.
  var ROLE_EMOJI = {
    LEAD: "🧭", CORE: "⚙️", FACE: "🎨", SHIELD: "🛡️",
    BREAKER: "💥", ROCKET: "🚀", GATE: "🚧"
  };

  // Holat
  var tasks = load();          // [{ id, text, role, done }]
  var filter = "all";          // "all" | "active" | "done"

  // DOM havolalari
  var form = document.getElementById("add-form");
  var input = document.getElementById("task-input");
  var roleSelect = document.getElementById("role-select");
  var listEl = document.getElementById("task-list");
  var emptyEl = document.getElementById("empty");
  var counterEl = document.getElementById("counter");
  var clearBtn = document.getElementById("clear-done");
  var filterBtns = document.querySelectorAll(".filters__btn");

  // --- Ma'lumotni saqlash / yuklash ---

  function load() {
    try {
      var raw = localStorage.getItem(STORAGE_KEY);
      var parsed = raw ? JSON.parse(raw) : [];
      return Array.isArray(parsed) ? parsed : [];
    } catch (err) {
      // Buzuq ma'lumot bo'lsa, bo'sh ro'yxat bilan davom etamiz (fail-safe).
      console.warn("Saqlangan vazifalarni o'qib bo'lmadi:", err);
      return [];
    }
  }

  function save() {
    try {
      localStorage.setItem(STORAGE_KEY, JSON.stringify(tasks));
    } catch (err) {
      console.warn("Vazifalarni saqlab bo'lmadi:", err);
    }
  }

  // Oddiy, tabriqli ID generatori (tashqi kutubxonasiz).
  function makeId() {
    return Date.now().toString(36) + Math.random().toString(36).slice(2, 7);
  }

  // --- Amallar ---

  function addTask(text, role) {
    var clean = text.trim();
    if (!clean) return;                 // bo'sh vazifa qo'shilmaydi
    tasks.push({ id: makeId(), text: clean, role: role, done: false });
    save();
    render();
  }

  function toggleTask(id) {
    tasks.forEach(function (t) {
      if (t.id === id) t.done = !t.done;
    });
    save();
    render();
  }

  function deleteTask(id) {
    tasks = tasks.filter(function (t) { return t.id !== id; });
    save();
    render();
  }

  function clearDone() {
    tasks = tasks.filter(function (t) { return !t.done; });
    save();
    render();
  }

  function visibleTasks() {
    if (filter === "active") return tasks.filter(function (t) { return !t.done; });
    if (filter === "done") return tasks.filter(function (t) { return t.done; });
    return tasks;
  }

  // --- Render ---

  // Matnni HTML sifatida emas, matn sifatida qo'yamiz (XSS'dan himoya).
  function render() {
    listEl.innerHTML = "";
    var shown = visibleTasks();

    shown.forEach(function (t) {
      var li = document.createElement("li");
      li.className = "task" + (t.done ? " is-done" : "");

      var check = document.createElement("input");
      check.type = "checkbox";
      check.className = "task__check";
      check.checked = t.done;
      check.setAttribute("aria-label", "Bajarildi deb belgilash");
      check.addEventListener("change", function () { toggleTask(t.id); });

      var span = document.createElement("span");
      span.className = "task__text";
      span.textContent = t.text;               // xavfsiz: matn sifatida

      var badge = document.createElement("span");
      badge.className = "task__role";
      badge.textContent = (ROLE_EMOJI[t.role] || "•") + " " + t.role;

      var del = document.createElement("button");
      del.className = "task__del";
      del.type = "button";
      del.textContent = "✕";
      del.setAttribute("aria-label", "O'chirish");
      del.addEventListener("click", function () { deleteTask(t.id); });

      li.appendChild(check);
      li.appendChild(span);
      li.appendChild(badge);
      li.appendChild(del);
      listEl.appendChild(li);
    });

    // Bo'sh holat va hisoblagich
    emptyEl.hidden = shown.length !== 0;
    var activeCount = tasks.filter(function (t) { return !t.done; }).length;
    counterEl.textContent = activeCount + " ta faol";
  }

  // --- Hodisalar (event listeners) ---

  form.addEventListener("submit", function (e) {
    e.preventDefault();
    addTask(input.value, roleSelect.value);
    input.value = "";
    input.focus();
  });

  clearBtn.addEventListener("click", clearDone);

  filterBtns.forEach(function (btn) {
    btn.addEventListener("click", function () {
      filter = btn.getAttribute("data-filter");
      filterBtns.forEach(function (b) { b.classList.remove("is-active"); });
      btn.classList.add("is-active");
      render();
    });
  });

  // Boshlang'ich chizish
  render();
})();
