// Two totals for our own server: how often the front page is opened, and how often a download link is pressed. The message is empty, nothing is stored on the device,
// and the page never waits for it. Coming from another page of this website is not a new visit. The privacy page says the same; change both together.
{
  const count = what => { fetch(`https://api.heartbeathunters.com/site/${what}`, { method: "POST", mode: "no-cors", credentials: "omit", referrerPolicy: "no-referrer", keepalive: true }).catch(() => {}); };
  if (location.hostname === "heartbeathunters.com") {
    if (!document.referrer.startsWith(location.origin + "/")) count("visit");
    document.addEventListener("click", e => { if (e.target.closest?.('a[href^="https://updates.heartbeathunters.com/android/"]')) count("download"); });
  }
}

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

// The clip loads only when somebody asks for it. Without this script the link opens the video by itself.
{
  const clip = document.getElementById("clip"), link = clip.querySelector("a");
  link.addEventListener("click", e => {
    e.preventDefault();
    const video = document.createElement("video");
    Object.assign(video, { src: link.href, poster: link.querySelector("img").src, controls: true, muted: true, playsInline: true, width: 498, height: 1080 });
    video.setAttribute("aria-label", link.dataset.label);
    link.replaceWith(video);
    clip.classList.add("playing");
    video.focus();
    video.play().catch(() => {}); // the controls are there if the browser does not start it
  });
}

// On phones the three pictures lie in a row that moves sideways, and the button goes to the next one.
{
  const turn = document.getElementById("turn"), row = turn.parentElement.querySelector("ol"), cards = [...row.children];
  const count = turn.querySelector("span"), button = turn.querySelector("button");
  const place = card => card.offsetLeft - cards[0].offsetLeft;
  const end = () => row.scrollWidth - row.clientWidth;
  let now = 0;
  function look() {
    turn.hidden = end() < 8;
    now = row.scrollLeft > end() - 8 ? cards.length - 1 : cards.reduce((best, card, i) => Math.abs(place(card) - row.scrollLeft) < Math.abs(place(cards[best]) - row.scrollLeft) ? i : best, 0);
    const text = `${now + 1} / ${cards.length}`;
    if (count.textContent !== text) count.textContent = text;
    button.textContent = now === cards.length - 1 ? button.dataset.again : button.dataset.next;
  }
  button.addEventListener("click", () => row.scrollTo({ left: now === cards.length - 1 ? 0 : place(cards[now + 1]), behavior: matchMedia("(prefers-reduced-motion: reduce)").matches ? "auto" : "smooth" }));
  row.addEventListener("scroll", look, { passive: true });
  addEventListener("resize", look);
  look();
}

// The page already has a link that always leads to the newest version, so the download works without this script. The script asks which
// version the game itself offers (latest.json, written by the publishing tool) and shows its number and size.
// The storage must allow this website to read that file (CORS policy of the bucket).
{
  const folder = "https://updates.heartbeathunters.com/android/";
  const box = document.getElementById("apk"), link = document.getElementById("apk-link"), state = document.getElementById("apk-state"), news = document.getElementById("news");
  let last = 0;

  async function look() {
    if (Date.now() - last < 60000) return;
    last = Date.now();
    try {
      const answer = await fetch(`${folder}latest.json?t=${last}`, { cache: "no-store", credentials: "omit", referrerPolicy: "no-referrer", signal: AbortSignal.timeout(15000) });
      if (answer.status === 404) { // the owner has withdrawn the version
        link.hidden = news.hidden = true;
        state.textContent = box.dataset.none;
        return;
      }
      if (!answer.ok) throw new Error(answer.status);
      const bytes = Uint8Array.from(atob((await answer.json()).data), c => c.charCodeAt(0));
      const info = JSON.parse(new TextDecoder().decode(bytes));
      const version = /^HeartbeatHunters-(\d+(?:\.\d+){1,3})\.apk$/.exec(info.file)?.[1];
      if (!version || !(info.size > 0)) throw new Error("unexpected answer");
      link.href = folder + info.file;
      link.textContent = box.dataset.label.replace("{v}", version);
      state.textContent = box.dataset.info.replace("{s}", Math.round(info.size / 1048576));
      link.hidden = false;
      const lines = (Array.isArray(info[document.documentElement.lang]) ? info[document.documentElement.lang] : []).filter(x => typeof x === "string" && x);
      news.querySelector("ul").replaceChildren(...lines.map(x => Object.assign(document.createElement("li"), { textContent: x })));
      news.hidden = !lines.length;
    } catch (e) {
      last = 0; // the link on the page stays; ask again when somebody comes back to it
    }
  }
  look();
  // The old file is deleted when a new version comes out, so a page that was open for a while looks again.
  document.addEventListener("visibilitychange", () => { if (!document.hidden) look(); });
  setInterval(() => { if (!document.hidden) look(); }, 300000);
}
