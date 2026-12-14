// Russian homepage: tools/case/index.html with every text swapped for Russian -> tools/case/ru.html (served at /ru).
// Like contentEdits in tools/content.mjs, every pair has to be found, or the script fails:
// an English edit that the dictionary does not know shows up here instead of slipping into /ru untranslated.
// Run after any change to the English homepage: node tools/i18n/home-ru.mjs
import fs from "node:fs";

const src = new URL("../case/index.html", import.meta.url);
const out = new URL("../case/ru.html", import.meta.url);

const DESC_EN = "Design lead with 8+ years of experience. I build design teams and ship AI products myself.";
const DESC_RU = "Дизайн-лид, больше 8 лет в профессии. Собираю дизайн-команды и сам делаю AI-продукты.";

const pairs = [
  ['<html lang="en">', '<html lang="ru">'],
  ["<title>Lukin Slava</title>", "<title>Слава Лукин</title>"],
  ['content="Lukin Slava"', 'content="Слава Лукин"'],
  [DESC_EN, DESC_RU],
  ['<link rel="canonical" href="https://lukinslava.github.io/">', '<link rel="canonical" href="https://lukinslava.github.io/ru">'],
  ['<meta property="og:url" content="https://lukinslava.github.io/">', '<meta property="og:url" content="https://lukinslava.github.io/ru">'],
  // header: the name leads to this page, the switch marks RU
  ['href="/" style="color:var(--strong);text-decoration:none">Slava Lukin</a>', 'href="/ru" style="color:var(--strong);text-decoration:none">Слава Лукин</a>'],
  ['<a class="lang-opt" href="/" data-lang="en" aria-current="true">EN</a>', '<a class="lang-opt" href="/" data-lang="en">EN</a>'],
  ['<a class="lang-opt" href="/ru" data-lang="ru">RU</a>', '<a class="lang-opt" href="/ru" data-lang="ru" aria-current="true">RU</a>'],
  // bio
  ["I'm a design lead with 8+ years of experience. I build design teams and ship AI products myself. Now I lead design at Pragmatica; before that I led a team at ",
   "Я дизайн-лид, в профессии больше 8 лет. Собираю дизайн-команды и сам делаю AI-продукты. Сейчас руковожу дизайном в Pragmatica, до этого вёл команду в "],
  ["</a> (Yandex Market, Mindbox) and worked at ", "</a> (Яндекс Маркет, Mindbox) и работал в "],
  ["<p>You can find me on <a", "<p>Пишите мне в <a"],
  [">Telegram</a>, read my <a", ">Telegram</a>, читайте мой <a"],
  [">channel</a>, or look at my <a", ">канал</a> или посмотрите <a"],
  [">CV</a>.</p>", ">резюме</a>.</p>"],
  // tabs
  ['aria-controls="p-ai">AI products</button>', 'aria-controls="p-ai">AI-продукты</button>'],
  ['aria-controls="p-cases">Cases</button>', 'aria-controls="p-cases">Кейсы</button>'],
  ['aria-controls="p-exp">Experience</button>', 'aria-controls="p-exp">Опыт</button>'],
  // AI products
  ["6,000+ designers narrowed to a shortlist of 30–60 per role.", "Из 6000+ дизайнеров — шорт-лист из 30–60 на вакансию."],
  ['aria-label="Next Quack feature"', 'aria-label="Следующая функция Quack"'],
  ['data-label="Lives in the notch"', 'data-label="Живёт в нотче"'],
  ['data-label="Clipboard, screenshots and links"', 'data-label="Буфер обмена, скриншоты и ссылки"'],
  ['data-label="Desktop cleanup in one click"', 'data-label="Уборка рабочего стола в один клик"'],
  ['data-label="A green dot when Claude is waiting"', 'data-label="Зелёная точка, когда Claude ждёт"'],
  ["A macOS app in the notch, built with Claude Code.", "Приложение для macOS в нотче, сделано с Claude Code."],
  ["<h3>Call planner</h3><span class=\"stat\">Web / Mobile ↗</span>", "<h3>Планировщик созвонов</h3><span class=\"stat\">Веб / мобайл ↗</span>"],
  ["Everyone paints the hours that suit them; the best slots come out on top.", "Каждый закрашивает удобные часы, лучшие слоты оказываются наверху."],
  ['aria-label="Next Travel journal feature"', 'aria-label="Следующая функция дневника путешествий"'],
  ['data-label="Light up the board"', 'data-label="Подсветить доску"'],
  ['data-label="Add a photo"', 'data-label="Добавить фото"'],
  ['data-label="Record a voice note"', 'data-label="Записать голосовую заметку"'],
  ["<h3>Travel journal</h3><span class=\"stat\">Mobile</span>", "<h3>Дневник путешествий</h3><span class=\"stat\">Мобайл</span>"],
  ["A trip board with photos and voice notes.", "Доска поездки с фото и голосовыми заметками."],
  // Cases
  ["<h3>Team from 2 to 5 designers</h3><p>Yandex Market, logistics</p>", "<h3>Команда с 2 до 5 дизайнеров</h3><p>Яндекс Маркет, логистика</p>"],
  ["<h3>The process that makes designers stronger</h3><p>Yandex Market, logistics</p>", "<h3>Процесс, который делает дизайнеров сильнее</h3><p>Яндекс Маркет, логистика</p>"],
  ["<h3>From one-week planning to product thinking</h3>", "<h3>От планирования на неделю к продуктовому мышлению</h3>"],
  ["AI shape recognition at RingCentral · ~$700K projected", "AI-распознавание фигур в RingCentral · ~$700K по прогнозу"],
  // Experience
  ['<span class="when">2025 — now</span>', '<span class="when">2025 — сейчас</span>'],
  ["Outstaff unit: matching and growing 40 designers", "Аутстафф-юнит: подбор и развитие 40 дизайнеров"],
  ["Product studio, teams of up to 12 designers", "Продуктовая студия, команды до 12 дизайнеров"],
  ["Video meetings and whiteboard", "Видеовстречи и онлайн-доска"],
  ["<b>Awards</b>", "<b>Награды</b>"],
  ['<p class="sub">Side projects</p>', '<p class="sub">Сайд-проекты</p>'],
  ["Several products built on proprietary AI", "Несколько продуктов на собственном AI"],
  ["First-session experience for a generative AI workspace", "Первая сессия в генеративном AI-воркспейсе"],
  // footer
  ["<span>© 2026 Slava Lukin</span>", "<span>© 2026 Слава Лукин</span>"],
  [">Channel</a>", ">Канал</a>"],
  [">CV</a>\n  </footer>", ">Резюме</a>\n  </footer>"],
];

let html = fs.readFileSync(src, "utf8");
const missing = [];
for (const [en, ru] of pairs) {
  if (!html.includes(en)) { missing.push(en); continue; }
  html = html.split(en).join(ru);
}
if (missing.length) {
  console.error("home-ru: not found in index.html:\n" + missing.map((s) => "  " + s).join("\n"));
  process.exit(1);
}
html = html.replace("<!-- Homepage since", "<!-- GENERATED by tools/i18n/home-ru.mjs from index.html, do not edit by hand.\n     Homepage since");
fs.writeFileSync(out, html);
console.log("home-ru: wrote tools/case/ru.html");
