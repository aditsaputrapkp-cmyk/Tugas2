// Merekam isi Console DevTools saat halaman KRS P7 dibuka.
// Pemakaian: node rekam-console.js <label>
// Hasil: console-<label>.json + layar-<label>.png
const { chromium } = require("playwright-core");
const fs = require("fs");
const path = require("path");

const label = process.argv[2] ?? "rekaman";
const CHROME = path.join(
  process.env.LOCALAPPDATA,
  "Google",
  "Chrome",
  "Application",
  "chrome.exe",
);

(async () => {
  const browser = await chromium.launch({ executablePath: CHROME, headless: true });
  const page = await browser.newPage();

  const catatan = [];

  page.on("console", (msg) => {
    catatan.push({
      jenis: `console.${msg.type()}`,
      teks: msg.text(),
      lokasi: msg.location(),
      waktu: new Date().toISOString(),
    });
  });

  page.on("pageerror", (err) => {
    catatan.push({
      jenis: "pageerror (uncaught)",
      teks: `${err.name}: ${err.message}`,
      waktu: new Date().toISOString(),
    });
  });

  page.on("requestfailed", (req) => {
    catatan.push({
      jenis: "requestfailed",
      teks: `${req.method()} ${req.url()} -> ${req.failure()?.errorText}`,
      waktu: new Date().toISOString(),
    });
  });

  page.on("response", (res) => {
    if (res.url().includes("8000")) {
      catatan.push({
        jenis: "response",
        teks: `HTTP ${res.status()} ${res.url()}`,
        waktu: new Date().toISOString(),
      });
    }
  });

  await page.goto("http://localhost:3000/", { waitUntil: "networkidle" });
  await page.waitForTimeout(2500);

  const teksHalaman = await page.locator("main").innerText();

  await page.screenshot({
    path: `layar-${label}.png`,
    fullPage: true,
  });

  fs.writeFileSync(
    `console-${label}.json`,
    JSON.stringify({ label, catatan, teksHalaman }, null, 2),
  );

  console.log(`=== ${label} ===`);
  for (const c of catatan) console.log(`[${c.jenis}] ${c.teks}`);
  console.log("--- teks halaman ---");
  console.log(teksHalaman);

  await browser.close();
})();
