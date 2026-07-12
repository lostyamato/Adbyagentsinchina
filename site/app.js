const AGE_KEY = "yebcn-age-ok-v1";

const ageGate = document.getElementById("age-gate");
const app = document.getElementById("app");
const enterBtn = document.getElementById("age-enter");

function unlock() {
  localStorage.setItem(AGE_KEY, "1");
  ageGate.hidden = true;
  app.hidden = false;
  app.classList.remove("is-locked");
}

if (localStorage.getItem(AGE_KEY) === "1") {
  unlock();
} else {
  app.hidden = false;
}

enterBtn?.addEventListener("click", unlock);

const categoryOrder = ["blogs", "reviews", "massage", "community"];
let activeCategory = "all";
let payload = null;

function catName(id) {
  return payload.categories.find((c) => c.id === id)?.name ?? id;
}

function renderFilters() {
  const host = document.getElementById("filters");
  const items = [
    { id: "all", name: "全部" },
    ...payload.categories.filter((c) =>
      payload.threads.some((t) => t.category === c.id)
    ),
  ];
  host.innerHTML = items
    .map(
      (c) =>
        `<button type="button" class="filter-btn${
          c.id === activeCategory ? " is-active" : ""
        }" data-cat="${c.id}" role="tab" aria-selected="${
          c.id === activeCategory
        }">${c.name}</button>`
    )
    .join("");

  host.querySelectorAll(".filter-btn").forEach((btn) => {
    btn.addEventListener("click", () => {
      activeCategory = btn.dataset.cat;
      renderFilters();
      renderThreads();
    });
  });
}

function renderThreads() {
  const list = document.getElementById("thread-list");
  const threads = payload.threads
    .filter((t) => activeCategory === "all" || t.category === activeCategory)
    .sort(
      (a, b) =>
        categoryOrder.indexOf(a.category) - categoryOrder.indexOf(b.category)
    );

  list.innerHTML = threads
    .map(
      (t, i) => `
      <article class="thread" style="animation-delay:${i * 40}ms">
        <div class="thread-meta">
          <span class="thread-cat">${catName(t.category)}</span>
          <span>${t.board}</span>
        </div>
        <h3>${escapeHtml(t.titleZh)}</h3>
        <p class="thread-summary">${escapeHtml(t.summaryZh)}</p>
        <div class="thread-tags">
          ${(t.tags || [])
            .map((tag) => `<span class="tag">${escapeHtml(tag)}</span>`)
            .join("")}
        </div>
        <a class="thread-link" href="${t.url}" target="_blank" rel="noopener noreferrer">查看原帖（西班牙文）</a>
      </article>`
    )
    .join("");
}

function escapeHtml(str) {
  return String(str)
    .replaceAll("&", "&amp;")
    .replaceAll("<", "&lt;")
    .replaceAll(">", "&gt;")
    .replaceAll('"', "&quot;");
}

async function boot() {
  const mod = await import("./data.js");
  payload = mod.default;
  document.getElementById("count").textContent = String(payload.threads.length);
  document.getElementById("fetched-at").textContent = payload.fetchedAt;
  document.getElementById("disclaimer").textContent = payload.disclaimer;
  document.getElementById("source-url").href = payload.source;
  document.getElementById("source-url").textContent = payload.sourceName;
  renderFilters();
  renderThreads();
}

boot().catch((err) => {
  document.getElementById("thread-list").innerHTML =
    `<p class="thread-summary">摘要数据加载失败：${escapeHtml(err.message)}</p>`;
});
