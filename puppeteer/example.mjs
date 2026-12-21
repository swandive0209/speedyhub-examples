// Puppeteer through a SpeedyHub residential proxy.
// Chromium's --proxy-server flag can't carry credentials, so use page.authenticate().
//   npm install
//   SPEEDYHUB_USER=... SPEEDYHUB_PASS=... node example.mjs
import puppeteer from 'puppeteer';
import crypto from 'node:crypto';

const {
  SPEEDYHUB_USER,
  SPEEDYHUB_PASS,
  SPEEDYHUB_HOST = 'uk-direct.speedyhub.net',
  SPEEDYHUB_PORT = '20811',
} = process.env;

const session = crypto.randomBytes(4).toString('hex'); // reuse to stay sticky, change to rotate

const browser = await puppeteer.launch({
  args: [`--proxy-server=http://${SPEEDYHUB_HOST}:${SPEEDYHUB_PORT}`],
});
try {
  const page = await browser.newPage();
  await page.authenticate({ username: `${SPEEDYHUB_USER}+${session}`, password: SPEEDYHUB_PASS });

  // Save bandwidth (billed per GB): skip heavy assets
  await page.setRequestInterception(true);
  page.on('request', (req) =>
    ['image', 'media', 'font'].includes(req.resourceType()) ? req.abort() : req.continue());

  await page.goto('https://api.ipify.org', { waitUntil: 'domcontentloaded', timeout: 60_000 });
  console.log('Exit IP:', await page.$eval('body', (el) => el.innerText));
} finally {
  await browser.close();
}
