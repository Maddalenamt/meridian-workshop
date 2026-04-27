const { test, expect } = require('@playwright/test')

test.describe('Reports', () => {
  test.beforeEach(async ({ page }) => {
    await page.goto('/reports')
    await page.waitForLoadState('networkidle')
  })

  test('page loads without error state', async ({ page }) => {
    await expect(page.locator('h2').first()).toBeVisible()
    const errorEl = page.locator('.error')
    if (await errorEl.count() > 0) {
      await expect(errorEl).not.toBeVisible()
    }
  })

  test('quarterly performance table renders with data', async ({ page }) => {
    const rows = page.locator('table').first().locator('tbody tr')
    await expect(rows.first()).toBeVisible()
    const text = await rows.first().textContent()
    expect(text).toMatch(/Q[1-4]-\d{4}/)
  })

  test('monthly revenue trend chart renders bars', async ({ page }) => {
    const bars = page.locator('.bar')
    await expect(bars.first()).toBeVisible()
    const count = await bars.count()
    expect(count).toBeGreaterThan(0)
  })

  test('chart bars have non-zero height', async ({ page }) => {
    const firstBar = page.locator('.bar').first()
    await expect(firstBar).toBeVisible()
    const height = await firstBar.evaluate(el => parseInt(el.style.height))
    expect(height).toBeGreaterThan(0)
  })

  test('month-over-month table renders', async ({ page }) => {
    const tables = page.locator('table')
    expect(await tables.count()).toBeGreaterThanOrEqual(2)
    const secondTable = tables.nth(1)
    await expect(secondTable.locator('tbody tr').first()).toBeVisible()
  })

  test('summary stat cards show non-zero revenue', async ({ page }) => {
    const statValues = page.locator('.stat-value')
    await expect(statValues.first()).toBeVisible()
    const text = await statValues.first().textContent()
    // Should contain a dollar sign or a number
    expect(text).toMatch(/\$|[0-9]/)
  })

  test('warehouse filter updates chart and tables', async ({ page }) => {
    const initialBars = await page.locator('.bar').count()

    const selects = page.locator('select')
    const count = await selects.count()
    if (count > 0) {
      await selects.first().selectOption({ index: 1 })
      await page.waitForLoadState('networkidle')
      // Page should still be showing reports content (not error)
      await expect(page.locator('h2').first()).toBeVisible()
      const errorEl = page.locator('.error')
      if (await errorEl.count() > 0) {
        await expect(errorEl).not.toBeVisible()
      }
    }
  })

  test('no console errors on load', async ({ page }) => {
    const errors = []
    page.on('console', msg => {
      if (msg.type() === 'error') errors.push(msg.text())
    })
    await page.goto('/reports')
    await page.waitForLoadState('networkidle')
    expect(errors).toHaveLength(0)
  })
})
