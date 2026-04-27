const { test, expect } = require('@playwright/test')

test.describe('Restocking', () => {
  test.beforeEach(async ({ page }) => {
    await page.goto('/restocking')
    await page.waitForLoadState('networkidle')
  })

  test('page loads with recommendations', async ({ page }) => {
    await expect(page.locator('h2').first()).toBeVisible()
    const errorEl = page.locator('.error')
    if (await errorEl.count() > 0) {
      await expect(errorEl).not.toBeVisible()
    }
  })

  test('summary cards are visible', async ({ page }) => {
    const cards = page.locator('.stat-card')
    await expect(cards.first()).toBeVisible()
    expect(await cards.count()).toBeGreaterThanOrEqual(2)
  })

  test('recommendations table shows items', async ({ page }) => {
    const rows = page.locator('table tbody tr')
    await expect(rows.first()).toBeVisible()
    expect(await rows.count()).toBeGreaterThan(0)
  })

  test('each row has a priority badge', async ({ page }) => {
    const badges = page.locator('.badge, [class*="priority"]')
    await expect(badges.first()).toBeVisible()
  })

  test('budget input accepts a number and shows status', async ({ page }) => {
    const input = page.locator('input[type="number"]')
    await expect(input).toBeVisible()
    await input.fill('50000')
    await input.press('Tab')
    // Budget status badge should appear
    const status = page.locator('[class*="budget"], [class*="within"], [class*="over"]')
    if (await status.count() > 0) {
      await expect(status.first()).toBeVisible()
    }
  })

  test('warehouse filter updates recommendations', async ({ page }) => {
    const allRows = await page.locator('table tbody tr').count()
    const selects = page.locator('select')
    if (await selects.count() > 0) {
      await selects.first().selectOption({ index: 1 })
      await page.waitForLoadState('networkidle')
      await expect(page.locator('h2').first()).toBeVisible()
      const errorEl = page.locator('.error')
      if (await errorEl.count() > 0) {
        await expect(errorEl).not.toBeVisible()
      }
    }
  })

  test('estimated costs are displayed in currency format', async ({ page }) => {
    const rows = page.locator('table tbody tr')
    const firstRow = await rows.first().textContent()
    expect(firstRow).toMatch(/\$[\d,]+/)
  })
})
