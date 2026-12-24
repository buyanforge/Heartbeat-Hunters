// The cottage on the front page: nine homes, by day and at dusk. Nothing is stored and nothing is sent.
{
  const $ = id => document.getElementById(id);
  const scene = $("scene"), pictures = { day: $("day"), dusk: $("dusk") }, light = $("light");
  const base = pictures.day.getAttribute("src").replace(/land-.*/, "");
  const lands = [...document.querySelectorAll("[data-land]")];
  let land = 2, time = "day", asked = 0;

  const file = t => `${base}land-${land}-${t}.webp`;
  const load = src => new Promise(done => { const i = new Image(); i.onload = i.onerror = done; i.src = src; });

  // The old picture stays until the new one is here. When somebody taps quickly, only the last choice counts.
  async function show() {
    const mine = ++asked, now = time, later = now === "day" ? "dusk" : "day";
    light.textContent = light.dataset[later];
    await load(file(now));
    if (mine !== asked) return;
    pictures[now].src = file(now);
    scene.classList.toggle("night", now === "dusk");
    await load(file(later)); // the same home at the other time, ready for the button
    if (mine === asked) setTimeout(() => { if (mine === asked) pictures[later].src = file(later); }, 1000);
  }

  lands.forEach(b => b.addEventListener("click", () => {
    land = +b.dataset.land;
    lands.forEach(x => x.setAttribute("aria-pressed", x === b));
    $("land").textContent = b.getAttribute("aria-label");
    $("who").textContent = b.dataset.who;
    show();
  }));
  light.addEventListener("click", () => { time = time === "day" ? "dusk" : "day"; show(); });
  light.hidden = false;
}
