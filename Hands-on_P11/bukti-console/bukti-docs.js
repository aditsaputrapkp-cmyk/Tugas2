// Mengambil bukti /docs untuk TODO 1 (GET /matkul).
//   01a-docs-get-matkul-params.png -> parameter query sks & batas (bawaan 13)
//   01b-docs-get-matkul-200.png    -> hasil Execute dengan sks=3
const { chromium } = require("playwright-core");
const path = require("path");

const KELUARAN = process.argv[2] ?? ".";
const CHROME = path.join(
  process.env.LOCALAPPDATA,
  "Google",
  "Chrome",
  "Application",
  "chrome.exe",
);

(async () => {
  const browser = await chromium.launch({ executablePath: CHROME, headless: true });
  const page = await browser.newPage({ viewport: { width: 1280, height: 1100 } });

  await page.goto("http://127.0.0.1:8000/docs", { waitUntil: "networkidle" });
  await page.waitForTimeout(1500);

  // Buka blok operasi GET /matkul lalu aktifkan "Try it out".
  const blok = page.locator(".opblock", {
    has: page.locator(".opblock-summary-path", { hasText: "/matkul" }),
  });
  await blok.locator(".opblock-summary").click();
  await page.waitForTimeout(800);
  await blok.getByRole("button", { name: "Try it out" }).click();
  await page.waitForTimeout(500);

  // Isi sks = 3; batas dibiarkan kosong supaya nilai bawaan 13 terlihat.
  await blok.getByPlaceholder("sks").fill("3");
  await page.waitForTimeout(300);

  await page.screenshot({
    path: path.join(KELUARAN, "01a-docs-get-matkul-params.png"),
    fullPage: true,
  });
  console.log("01a-docs-get-matkul-params.png dibuat");

  await blok.getByRole("button", { name: "Execute" }).click();
  await page.waitForTimeout(2500);

  await page.screenshot({
    path: path.join(KELUARAN, "01b-docs-get-matkul-200.png"),
    fullPage: true,
  });
  console.log("01b-docs-get-matkul-200.png dibuat");

  // Ambil dari tabel "Server response" (live), bukan dari tabel Responses contoh.
  const live = blok.locator("table.live-responses-table");
  const status = await live.locator("tbody .response-col_status").first().innerText();
  const body = await live.locator(".response-col_description pre").first().innerText();
  console.log("status:", status.trim());
  console.log("body:", body.trim());

  await browser.close();
})();
