// Playwright (Node.js) through a SpeedyHub residential proxy.
//   npm install && npx playwright install chromium
//   SPEEDYHUB_USER=... SPEEDYHUB_PASS=... node example.mjs
import { chromium } from 'playwright';
import crypto from 'node:crypto';

const {
  SPEEDYHUB_USER,
  SPEEDYHUB_PASS,
  SPEEDYHUB_HOST = 'uk-direct.speedyhub.net',
  SPEEDYHUB_PORT = '20811',
} = process.env;

const session = crypto.randomBytes(4).toString('hex'); // reuse to stay sticky, change to rotate

const browser = await chromium.launch({
  proxy: {
    server: `http://${SPEEDYHUB_HOST}:${SPEEDYHUB_PORT}`,
    username: `${SPEEDYHUB_USER}+${session}`, // the +session suffix is required
    password: SPEEDYHUB_PASS,
  },
});
const page = await browser.newPage();
// Save bandwidth (billed per GB): skip heavy assets
await page.route('**/*', (route) =>
  ['image', 'media', 'font'].includes(route.request().resourceType()) ? route.abort() : route.continue());
await page.goto('https://api.ipify.org', { timeout: 60_000 });
console.log('Exit IP:', await page.textContent('body'));
await browser.close();
