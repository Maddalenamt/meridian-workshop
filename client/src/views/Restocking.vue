<template>
  <div class="restocking">
    <div class="page-header">
      <h2>{{ t('restocking.title') }}</h2>
      <p>{{ t('restocking.description') }}</p>
    </div>

    <div v-if="loading" class="loading">{{ t('restocking.loading') }}</div>
    <div v-else-if="error" class="error">{{ error }}</div>
    <div v-else>
      <!-- Budget Input -->
      <div class="card budget-card">
        <label class="budget-label" for="budget-input">{{ t('restocking.budgetCeiling') }}</label>
        <div class="budget-input-row">
          <span class="currency-prefix">$</span>
          <input
            id="budget-input"
            v-model.number="budgetCeiling"
            type="number"
            min="0"
            step="1000"
            class="budget-input"
            :placeholder="t('restocking.budgetPlaceholder')"
          />
          <span
            v-if="budgetCeiling > 0"
            :class="['budget-status-badge', budgetExceeded ? 'over-budget' : 'within-budget']"
          >
            {{ budgetExceeded ? t('restocking.overBudget') : t('restocking.withinBudget') }}
          </span>
        </div>
      </div>

      <!-- Summary Cards -->
      <div class="stats-grid">
        <div class="stat-card">
          <div class="stat-label">{{ t('restocking.itemsRecommended') }}</div>
          <div class="stat-value">{{ sortedRecommendations.length }}</div>
        </div>
        <div class="stat-card">
          <div class="stat-label">{{ t('restocking.totalCost') }}</div>
          <div class="stat-value">{{ formatCurrency(totalEstimatedCost) }}</div>
        </div>
        <div class="stat-card" :class="{ 'stat-card--muted': !budgetCeiling }">
          <div class="stat-label">{{ t('restocking.withinBudget') }}</div>
          <div class="stat-value">
            <span v-if="budgetCeiling > 0">{{ itemsWithinBudgetCount }}</span>
            <span v-else class="muted-value">—</span>
          </div>
        </div>
      </div>

      <!-- Recommendations Table -->
      <div class="card">
        <div class="card-header">
          <h3 class="card-title">{{ t('restocking.title') }}</h3>
        </div>

        <div v-if="sortedRecommendations.length === 0" class="empty-state">
          {{ t('restocking.noRecommendations') }}
        </div>

        <div v-else class="table-container">
          <table class="restocking-table">
            <thead>
              <tr>
                <th>{{ t('restocking.item') }}</th>
                <th>{{ t('restocking.warehouse') }}</th>
                <th>{{ t('restocking.currentStock') }} / {{ t('restocking.reorderPoint') }}</th>
                <th>{{ t('restocking.recommendedQty') }}</th>
                <th>{{ t('restocking.unitCost') }}</th>
                <th>{{ t('restocking.estimatedCost') }}</th>
                <th>{{ t('restocking.priority') }}</th>
                <th>{{ t('restocking.trend') }}</th>
              </tr>
            </thead>
            <tbody>
              <tr
                v-for="item in sortedRecommendations"
                :key="item.id"
                :class="{ 'row-over-budget': budgetCeiling > 0 && isOverBudgetRow(item) }"
              >
                <td>
                  <div class="item-name">{{ item.name }}</div>
                  <div class="item-sku">{{ item.sku }}</div>
                </td>
                <td>{{ item.warehouse }}</td>
                <td>
                  <div class="stock-cell">
                    <span class="stock-value">{{ item.quantity_on_hand }}</span>
                    <span class="stock-divider">/</span>
                    <span class="reorder-value">{{ item.reorder_point }}</span>
                  </div>
                </td>
                <td>{{ item.recommended_qty.toLocaleString() }}</td>
                <td>{{ formatCurrency(item.unit_cost) }}</td>
                <td>
                  <strong>{{ formatCurrency(item.estimated_cost) }}</strong>
                </td>
                <td>
                  <span :class="['badge', priorityClass(item.priority)]">
                    {{ item.priority }}
                  </span>
                </td>
                <td>
                  <span :class="['badge', trendClass(item.demand_trend)]">
                    {{ item.demand_trend }}
                  </span>
                </td>
              </tr>
            </tbody>
          </table>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
import { ref, computed, watch, onMounted } from 'vue'
import { api } from '../api'
import { useFilters } from '../composables/useFilters'
import { useI18n } from '../composables/useI18n'

const PRIORITY_ORDER = { high: 0, medium: 1, low: 2 }

export default {
  name: 'Restocking',
  setup() {
    const { t } = useI18n()
    const { selectedLocation, selectedCategory, getCurrentFilters } = useFilters()

    const loading = ref(true)
    const error = ref(null)
    const recommendations = ref([])
    const budgetCeiling = ref(null)

    // Sort: priority high → medium → low, then estimated_cost descending
    const sortedRecommendations = computed(() => {
      return [...recommendations.value].sort((a, b) => {
        const priorityDiff =
          (PRIORITY_ORDER[a.priority] ?? 3) - (PRIORITY_ORDER[b.priority] ?? 3)
        if (priorityDiff !== 0) return priorityDiff
        return b.estimated_cost - a.estimated_cost
      })
    })

    const totalEstimatedCost = computed(() =>
      sortedRecommendations.value.reduce((sum, item) => sum + item.estimated_cost, 0)
    )

    // Running total used to determine which rows fit within the budget ceiling
    const budgetRunningTotals = computed(() => {
      let running = 0
      return sortedRecommendations.value.map(item => {
        running += item.estimated_cost
        return running
      })
    })

    const budgetExceeded = computed(() => {
      if (!budgetCeiling.value) return false
      return totalEstimatedCost.value > budgetCeiling.value
    })

    const itemsWithinBudgetCount = computed(() => {
      if (!budgetCeiling.value) return sortedRecommendations.value.length
      return budgetRunningTotals.value.filter(total => total <= budgetCeiling.value).length
    })

    // A row is "over budget" when its running total exceeds the ceiling
    const isOverBudgetRow = (item) => {
      if (!budgetCeiling.value) return false
      const idx = sortedRecommendations.value.findIndex(r => r.id === item.id)
      if (idx === -1) return false
      return budgetRunningTotals.value[idx] > budgetCeiling.value
    }

    const loadData = async () => {
      try {
        loading.value = true
        error.value = null
        recommendations.value = await api.getRestockingRecommendations(getCurrentFilters())
      } catch (err) {
        console.error('Failed to load restocking recommendations:', err)
        error.value = 'Failed to load restocking recommendations: ' + err.message
      } finally {
        loading.value = false
      }
    }

    watch([selectedLocation, selectedCategory], loadData)
    onMounted(loadData)

    const formatCurrency = (num) => {
      if (num == null) return '$0.00'
      return '$' + Number(num).toLocaleString('en-US', { minimumFractionDigits: 2, maximumFractionDigits: 2 })
    }

    const priorityClass = (priority) => {
      if (priority === 'high') return 'badge-danger'
      if (priority === 'medium') return 'badge-warning'
      return 'badge-info'
    }

    const trendClass = (trend) => {
      if (trend === 'increasing') return 'badge-success'
      if (trend === 'decreasing') return 'badge-danger'
      return 'badge-neutral'
    }

    return {
      t,
      loading,
      error,
      recommendations,
      budgetCeiling,
      sortedRecommendations,
      totalEstimatedCost,
      budgetExceeded,
      itemsWithinBudgetCount,
      isOverBudgetRow,
      formatCurrency,
      priorityClass,
      trendClass
    }
  }
}
</script>

<style scoped>
.restocking {
  padding: 0;
}

.page-header {
  margin-bottom: 1.5rem;
}

.page-header h2 {
  font-size: 1.5rem;
  font-weight: 700;
  color: #0f172a;
  margin: 0 0 0.25rem 0;
}

.page-header p {
  color: #64748b;
  margin: 0;
  font-size: 0.9rem;
}

/* Budget card */
.card {
  background: white;
  border-radius: 12px;
  padding: 1.5rem;
  margin-bottom: 1.5rem;
  box-shadow: 0 1px 3px rgba(0, 0, 0, 0.1);
  border: 1px solid #e2e8f0;
}

.budget-card {
  display: flex;
  flex-direction: column;
  gap: 0.75rem;
}

.budget-label {
  font-size: 0.875rem;
  font-weight: 600;
  color: #0f172a;
}

.budget-input-row {
  display: flex;
  align-items: center;
  gap: 0.5rem;
  flex-wrap: wrap;
}

.currency-prefix {
  font-size: 1.125rem;
  font-weight: 600;
  color: #64748b;
}

.budget-input {
  border: 1px solid #e2e8f0;
  border-radius: 8px;
  padding: 0.5rem 0.75rem;
  font-size: 1rem;
  color: #0f172a;
  width: 240px;
  outline: none;
  transition: border-color 0.15s;
}

.budget-input:focus {
  border-color: #3b82f6;
  box-shadow: 0 0 0 3px rgba(59, 130, 246, 0.15);
}

.budget-status-badge {
  padding: 0.25rem 0.875rem;
  border-radius: 9999px;
  font-size: 0.8125rem;
  font-weight: 600;
}

.within-budget {
  background: #dcfce7;
  color: #166534;
}

.over-budget {
  background: #fee2e2;
  color: #991b1b;
}

/* Summary stat cards */
.stats-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
  gap: 1rem;
  margin-bottom: 1.5rem;
}

.stat-card {
  background: white;
  border-radius: 12px;
  padding: 1.5rem;
  box-shadow: 0 1px 3px rgba(0, 0, 0, 0.1);
  border: 1px solid #e2e8f0;
  border-left: 4px solid #3b82f6;
  transition: border-color 0.2s;
}

.stat-card--muted {
  border-left-color: #e2e8f0;
}

.stat-label {
  font-size: 0.875rem;
  color: #64748b;
  margin-bottom: 0.5rem;
}

.stat-value {
  font-size: 1.875rem;
  font-weight: 700;
  color: #0f172a;
}

.muted-value {
  color: #94a3b8;
  font-weight: 400;
}

/* Card header */
.card-header {
  margin-bottom: 1.25rem;
}

.card-title {
  font-size: 1.125rem;
  font-weight: 600;
  color: #0f172a;
  margin: 0;
}

/* Table */
.table-container {
  overflow-x: auto;
}

.restocking-table {
  width: 100%;
  border-collapse: collapse;
  min-width: 800px;
}

.restocking-table th {
  background: #f8fafc;
  padding: 0.75rem 1rem;
  text-align: left;
  font-weight: 600;
  font-size: 0.8125rem;
  color: #64748b;
  border-bottom: 2px solid #e2e8f0;
  white-space: nowrap;
}

.restocking-table td {
  padding: 0.875rem 1rem;
  border-bottom: 1px solid #e2e8f0;
  color: #0f172a;
  font-size: 0.9rem;
  vertical-align: middle;
}

.restocking-table tbody tr:hover {
  background: #f8fafc;
}

.restocking-table tbody tr:last-child td {
  border-bottom: none;
}

/* Over-budget rows are de-emphasized */
.row-over-budget {
  opacity: 0.45;
}

/* Item cell */
.item-name {
  font-weight: 600;
  color: #0f172a;
  margin-bottom: 0.125rem;
}

.item-sku {
  font-size: 0.75rem;
  color: #94a3b8;
  font-family: monospace;
}

/* Stock cell */
.stock-cell {
  display: flex;
  align-items: center;
  gap: 0.25rem;
}

.stock-value {
  font-weight: 600;
  color: #dc2626;
}

.stock-divider {
  color: #94a3b8;
}

.reorder-value {
  color: #64748b;
}

/* Badges */
.badge {
  display: inline-block;
  padding: 0.2rem 0.65rem;
  border-radius: 9999px;
  font-size: 0.75rem;
  font-weight: 600;
  text-transform: capitalize;
  white-space: nowrap;
}

.badge-danger {
  background: #fee2e2;
  color: #991b1b;
}

.badge-warning {
  background: #fef3c7;
  color: #92400e;
}

.badge-info {
  background: #dbeafe;
  color: #1e40af;
}

.badge-success {
  background: #dcfce7;
  color: #166534;
}

.badge-neutral {
  background: #f1f5f9;
  color: #475569;
}

/* Empty / loading / error */
.empty-state {
  text-align: center;
  padding: 3rem 1rem;
  color: #94a3b8;
  font-size: 1rem;
}

.loading {
  text-align: center;
  padding: 3rem;
  color: #64748b;
}

.error {
  background: #fee2e2;
  color: #991b1b;
  padding: 1rem;
  border-radius: 8px;
  margin: 1rem 0;
}
</style>
