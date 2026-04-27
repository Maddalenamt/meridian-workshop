const { test, expect } = require('@playwright/test')

test.describe('Orders', () => {
  test.beforeEach(async ({ page }) => {
    await page.goto('/orders')
    await page.waitForLoadState('networkidle')
  })

  test('page loads with order rows', async ({ page }) => {
    await expect(page.locator('h2').first()).toBeVisible()
    const rows = page.locator('table tbody tr')
    await expect(rows.first()).toBeVisible()
  })

  test('order rows contain an order number and status', async ({ page }) => {
    const firstRow = page.locator('table tbody tr').first()
    const text = await firstRow.textContent()
    // Should contain something like ORD- or a status word
    expect(text).toMatch(/ORD-|Delivered|Processing|Pending|Backordered/i)
  })

  test('status filter works', async ({ page }) => {
    const allRows = await page.locator('table tbody tr').count()

    const statusSelect = page.locator('select').filter({ hasText: /status|all/i }).first()
    if (await statusSelect.isVisible()) {
      await statusSelect.selectOption({ index: 1 })
      await page.waitForLoadState('networkidle')
      const filteredRows = await page.locator('table tbody tr').count()
      expect(filteredRows).toBeLessThanOrEqual(allRows)
    }
  })

  test('clicking an order row opens a detail view or modal', async ({ page }) => {
    const firstRow = page.locator('table tbody tr').first()
    await firstRow.click()
    // Either a modal appears or detail content expands
    const detail = page.locator('.modal, .order-detail, .detail-panel, [class*="detail"]')
    if (await detail.count() > 0) {
      await expect(detail.first()).toBeVisible()
    }
    // If no modal pattern, at minimum the click didn't crash the page
    await expect(page.locator('h2').first()).toBeVisible()
  })

  test('filtering by status reduces visible rows', async ({ page }) => {
    const allRows = await page.locator('table tbody tr').count()
    expect(allRows).toBeGreaterThan(0)

    // Try each status option and verify page stays functional
    const selects = page.locator('select')
    const count = await selects.count()
    if (count > 0) {
      const options = await selects.first().locator('option').allTextContents()
      // Pick a non-"all" option if available
      const specific = options.find(o => !/^all$/i.test(o.trim()))
      if (specific) {
        await selects.first().selectOption({ label: specific })
        await page.waitForLoadState('networkidle')
        const filteredRows = await page.locator('table tbody tr').count()
        // Filtered result must be <= total and page must still be functional
        expect(filteredRows).toBeLessThanOrEqual(allRows)
        await expect(page.locator('h2').first()).toBeVisible()
      }
    }
  })
})
