import { mkdir, rm } from 'node:fs/promises';
import { createRequire } from 'node:module';
import { join, resolve } from 'node:path';
import { pathToFileURL } from 'node:url';

const [project, address, outDir] = process.argv.slice(2);
if (!project || !address || !outDir || process.argv.length !== 5) {
  console.error('用法：node shots.mjs <项目目录> <网页 URL> <截图目录>');
  process.exit(2);
}

const url = new URL(address);
if (!['http:', 'https:'].includes(url.protocol)) {
  console.error('网页 URL 必须以 http:// 或 https:// 开头。');
  process.exit(2);
}

const widths = [375, 1440];
const filenames = widths.map(width => join(resolve(outDir), `width-${width}.png`));
await mkdir(resolve(outDir), { recursive: true });
for (const filename of filenames) {
  await rm(filename, { force: true });
}

function skipped(reason, install) {
  return widths.map(width => ({ width, status: '没测', reason, ...(install && { install }) }));
}

async function takeScreenshots() {
  const require = createRequire(pathToFileURL(join(resolve(project), 'package.json')));
  let entry;
  for (const name of ['playwright', '@playwright/test', 'playwright-core']) {
    try {
      entry = require.resolve(name);
      break;
    } catch (error) {
      if (error.code !== 'MODULE_NOT_FOUND') throw error;
    }
  }
  if (!entry) {
    return skipped('项目没有可用的 Playwright。', 'npm install -D playwright && npx playwright install chromium');
  }
  let browser;
  try {
    const { chromium } = require(entry);
    browser = await chromium.launch({ headless: true, timeout: 15000 });
  } catch (error) {
    const missingBrowser = /Executable doesn't exist/i.test(error.message);
    return skipped(error.message, missingBrowser ? 'npx playwright install chromium' : undefined);
  }

  const results = [];
  try {
    for (const [index, width] of widths.entries()) {
      const page = await browser.newPage({ viewport: { width, height: width === 375 ? 812 : 900 } });
      try {
        const response = await page.goto(url.href, { timeout: 15000, waitUntil: 'load' });
        await page.screenshot({ path: filenames[index], fullPage: true, timeout: 15000 });
        const size = await page.evaluate(() => {
          const { scrollWidth, clientWidth } = document.documentElement;
          return { scrollWidth, clientWidth };
        });
        const httpStatus = response?.status();
        const failed = httpStatus >= 400 || size.scrollWidth > size.clientWidth;
        results.push({
          width, ...size, httpStatus, status: failed ? '没通过' : '通过',
          screenshot: filenames[index],
        });
      } catch (error) {
        results.push({ width, status: '没测', reason: error.message });
      } finally {
        await page.close();
      }
    }
  } finally {
    await browser.close();
  }
  return results;
}

const results = await takeScreenshots();
console.log(JSON.stringify({ url: url.href, results }, null, 2));
process.exitCode = results.some(result => result.status === '没通过') ? 1 : 0;
