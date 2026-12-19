const theme = document.querySelector("#theme");
const preference = window.matchMedia("(prefers-color-scheme: dark)");
let choice;
try {
  choice = localStorage.getItem("aosar-portal-theme");
} catch {
  // Storage can be disabled. The toggle still works for this page.
}

function syncTheme() {
  const dark = choice ? choice === "dark" : preference.matches;
  document.documentElement.classList.toggle("dark", dark);
  theme.setAttribute("aria-pressed", String(dark));
  theme.querySelector("use").setAttribute("href", dark ? "#i-sun" : "#i-moon");
}

syncTheme();
theme.hidden = false;
theme.onclick = () => {
  choice = document.documentElement.classList.contains("dark") ? "light" : "dark";
  syncTheme();
  try { localStorage.setItem("aosar-portal-theme", choice); } catch { /* Optional. */ }
};
preference.addEventListener("change", syncTheme);

const search = document.querySelector(".search");
const dialog = document.querySelector("dialog");
const input = dialog.querySelector("input");
const results = document.querySelector("#results");
const topics = [...document.querySelectorAll("[data-search]")].map(link => {
  const item = document.createElement("a");
  item.href = link.href;
  item.textContent = (link.querySelector("h3") || link).textContent;
  item.append(document.querySelector(".card > .icon").cloneNode(true));
  const terms = [link.dataset.search, link.textContent, decodeURI(link.pathname)].join(" ");
  return {item, terms: terms.toLowerCase()};
});

function filterTopics() {
  const words = input.value.trim().toLowerCase().split(/\s+/);
  const matches = topics.filter(({terms}) => words.every(word => terms.includes(word)));
  results.replaceChildren(...matches.map(({item}) => item));
  results.scrollTop = 0;
  dialog.querySelector("[role=status]").hidden = matches.length !== 0;
}

if (/Mac/.test(navigator.platform)) search.querySelector("kbd").textContent = "⌘ K";
search.hidden = false;
search.onclick = () => {
  input.value = "";
  filterTopics();
  dialog.showModal();
  input.focus();
};
input.oninput = filterTopics;
dialog.onclick = event => {
  if (event.target === dialog || event.target.closest("a")) dialog.close();
};
document.addEventListener("keydown", event => {
  if (event.isComposing) return;
  if ((event.metaKey || event.ctrlKey) && event.key.toLowerCase() === "k") {
    event.preventDefault();
    if (!dialog.open) search.click();
    else input.select();
  } else if (dialog.open && event.key === "Enter" && event.target === input) {
    event.preventDefault();
    results.firstElementChild?.click();
  } else if (dialog.open && ["ArrowDown", "ArrowUp"].includes(event.key)) {
    event.preventDefault();
    const active = document.activeElement;
    if (event.key === "ArrowDown") {
      (active.closest("#results") ? active.nextElementSibling : results.firstElementChild)?.focus();
    } else {
      (active.closest("#results") && active.previousElementSibling || input).focus();
    }
  }
});
