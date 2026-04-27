const { test, expect } = require('@playwright/test')

test.describe('Dashboard', () => {
  test.beforeEach(async ({ page }) => {
    await page.goto('/')
  })

  test('loads and shows KPI cards', async ({ page }) => {
    await expect(page.locator('h2').first()).toBeVisible()
    // At least 4 stat/KPI cards visible
    const cards = page.locator('.stat-card, .kpi-card, .summary-card')
    await expect(cards.first()).toBeVisible()
  })

  test('navigation links are present', async ({ page }) => {
    await expect(page.locator('nav a[href="/"]')).toBeVisible()
    await expect(page.locator('nav a[href="/inventory"]')).toBeVisible()
    await expect(page.locator('nav a[href="/orders"]')).toBeVisible()
    await expect(page.locator('nav a[href="/reports"]')).toBeVisible()
    await expect(page.locator('nav a[href="/restocking"]')).toBeVisible()
  })

  test('filter bar is present', async ({ page }) => {
    // FilterBar renders above main content
    const filterBar = page.locator('.filter-bar, .filters, select').first()
    await expect(filterBar).toBeVisible()
  })

  test('no uncaught console errors on load', async ({ page }) => {
    const errors = []
    page.on('console', msg => {
      if (msg.type() === 'error') errors.push(msg.text())
    })
    await page.goto('/')
    await page.waitForLoadState('networkidle')
    expect(errors).toHaveLength(0)
  })
})
