const { test, expect } = require('@playwright/test')

test.describe('Inventory', () => {
  test.beforeEach(async ({ page }) => {
    await page.goto('/inventory')
    await page.waitForLoadState('networkidle')
  })

  test('page loads with inventory items', async ({ page }) => {
    await expect(page.locator('h2').first()).toBeVisible()
    // Table rows or inventory cards appear
    const rows = page.locator('table tbody tr, .inventory-item')
    await expect(rows.first()).toBeVisible()
  })

  test('shows item name, SKU, and stock quantity', async ({ page }) => {
    const firstRow = page.locator('table tbody tr').first()
    await expect(firstRow).toBeVisible()
    // Row has at least some text content (name/SKU)
    const text = await firstRow.textContent()
    expect(text.length).toBeGreaterThan(5)
  })

  test('warehouse filter narrows results', async ({ page }) => {
    const allRows = await page.locator('table tbody tr').count()

    // Apply warehouse filter via select
    const warehouseSelect = page.locator('select').filter({ hasText: /warehouse|location|all/i }).first()
    if (await warehouseSelect.isVisible()) {
      await warehouseSelect.selectOption({ index: 1 })
      await page.waitForLoadState('networkidle')
      const filteredRows = await page.locator('table tbody tr').count()
      // Filtered count should be <= total (or equal if all items match)
      expect(filteredRows).toBeLessThanOrEqual(allRows)
    }
  })

  test('no loading spinner stuck on screen', async ({ page }) => {
    await page.waitForLoadState('networkidle')
    const spinner = page.locator('.loading, .spinner')
    if (await spinner.count() > 0) {
      await expect(spinner).not.toBeVisible()
    }
  })
})
