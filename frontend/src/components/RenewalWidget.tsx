import { useTranslation } from 'react-i18next'
import type { Policy } from '../api/client'

interface Props {
  renewals: Policy[]
}

export default function RenewalWidget({ renewals }: Props) {
  const { t } = useTranslation()

  const daysUntil = (dateStr: string) => {
    const diff = new Date(dateStr).getTime() - Date.now()
    return Math.ceil(diff / (1000 * 60 * 60 * 24))
  }

  return (
    <div className="bg-white rounded-xl border border-gray-200 p-6">
      <h2 className="text-lg font-semibold text-gray-900 mb-4">{t('dashboard.upcomingRenewals')}</h2>
      {renewals.length === 0 ? (
        <p className="text-gray-500 text-sm">{t('tasks.noTasks')}</p>
      ) : (
        <ul className="space-y-3">
          {renewals.map((policy) => (
            <li key={policy.id} className="flex items-center justify-between">
              <div>
                <p className="text-sm font-medium text-gray-900">{policy.name}</p>
                <p className="text-xs text-gray-500">{policy.insurer}</p>
              </div>
              <span className="inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-medium bg-yellow-100 text-yellow-800">
                {daysUntil(policy.renewal_date)} {t('dashboard.daysLeft')}
              </span>
            </li>
          ))}
        </ul>
      )}
    </div>
  )
}
