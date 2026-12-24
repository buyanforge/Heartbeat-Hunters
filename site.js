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

// The download always offers the version that the game itself offers as an update. The publishing tool writes it into latest.json,
// so this website does not change for a new version. The storage must allow this website to read that file (CORS policy of the bucket).
{
  const folder = "https://updates.heartbeathunters.com/android/";
  const box = document.getElementById("apk"), link = document.getElementById("apk-link"), state = document.getElementById("apk-state");
  let last = 0;

  async function look() {
    if (Date.now() - last < 60000) return;
    last = Date.now();
    try {
      const answer = await fetch(`${folder}latest.json?t=${last}`, { cache: "no-store", credentials: "omit", referrerPolicy: "no-referrer", signal: AbortSignal.timeout(15000) });
      if (!answer.ok) throw new Error(answer.status);
      const bytes = Uint8Array.from(atob((await answer.json()).data), c => c.charCodeAt(0));
      const info = JSON.parse(new TextDecoder().decode(bytes));
      const version = /^HeartbeatHunters-(\d+(?:\.\d+){1,3})\.apk$/.exec(info.file)?.[1];
      if (!version || !(info.size > 0)) throw new Error("unexpected answer");
      link.href = folder + info.file;
      link.textContent = box.dataset.label.replace("{v}", version);
      state.textContent = box.dataset.info.replace("{s}", Math.round(info.size / 1048576));
      link.hidden = false;
    } catch (e) {
      last = 0; // try again when somebody comes back to the page
      link.hidden = true;
      state.textContent = box.dataset.none;
    }
  }
  look();
  // The old file is deleted when a new version comes out, so a page that was open for a while looks again.
  document.addEventListener("visibilitychange", () => { if (!document.hidden) look(); });
  setInterval(() => { if (!document.hidden) look(); }, 300000);
}
