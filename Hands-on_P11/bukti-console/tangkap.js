// Membuat ulang tangkapan layar P7 untuk dilampirkan pada laporan P11.
// Pemakaian:
//   node tangkap.js sebelum   -> 04-sebelum-cors.png   (API tanpa CORSMiddleware)
//   node tangkap.js sesudah   -> 05-sesudah-cors.png, 06-krs-tabel.png, 07-form-galat.png
//                                (API dengan CORSMiddleware)
const { chromium } = require("playwright-core");
const path = require("path");

const mode = process.argv[2] ?? "sesudah";
const KELUARAN = process.argv[3] ?? ".";
const CHROME = path.join(
  process.env.LOCALAPPDATA,
  "Google",
  "Chrome",
  "Application",
  "chrome.exe",
);

(async () => {
  const browser = await chromium.launch({ executablePath: CHROME, headless: true });
  const page = await browser.newPage({ viewport: { width: 1280, height: 800 } });

  const galat = [];
  page.on("console", (m) => {
    if (m.type() === "error") galat.push(m.text());
  });

  await page.goto("http://localhost:3000/", { waitUntil: "networkidle" });
  await page.waitForTimeout(1500);

  if (mode === "sebelum") {
    await page.screenshot({
      path: path.join(KELUARAN, "04-sebelum-cors.png"),
      fullPage: true,
    });
    console.log("04-sebelum-cors.png dibuat");
  } else {
    await page.screenshot({
      path: path.join(KELUARAN, "05-sesudah-cors.png"),
      fullPage: true,
    });
    console.log("05-sesudah-cors.png dibuat");

    // Ambil dua mata kuliah, lalu pindah ke halaman KRS lewat Link supaya
    // state Context tidak hilang (page.goto akan me-reset state).
    await page.getByRole("button", { name: "Ambil mata kuliah" }).nth(0).click();
    await page.getByRole("button", { name: "Ambil mata kuliah" }).nth(0).click();
    await page.getByRole("link", { name: "KRS" }).click();
    await page.waitForURL("**/krs");
    await page.waitForTimeout(500);

    await page.screenshot({
      path: path.join(KELUARAN, "06-krs-tabel.png"),
      fullPage: true,
    });
    console.log("06-krs-tabel.png dibuat");

    // Isi formulir dengan nilai tidak sah agar pesan galat muncul di dekat kolom.
    await page.getByLabel("Kode").fill("IF25-1");
    await page.getByLabel("Nama").fill("Al");
    await page.getByLabel("SKS").fill("9");
    await page.getByRole("button", { name: "Tambah" }).click();
    await page.waitForTimeout(500);

    await page.screenshot({
      path: path.join(KELUARAN, "07-form-galat.png"),
      fullPage: true,
    });
    console.log("07-form-galat.png dibuat");
  }

  const teks = await page.locator("main").innerText();
  console.log("--- teks halaman ---");
  console.log(teks);
  if (galat.length) {
    console.log("--- console.error ---");
    for (const g of galat) console.log(g);
  }

  await browser.close();
})();
