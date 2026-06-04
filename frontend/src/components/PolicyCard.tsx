import { useTranslation } from 'react-i18next'
import { Link } from 'react-router-dom'
import type { Policy } from '../api/client'

const statusColors: Record<string, string> = {
  active: 'bg-green-100 text-green-700',
  expired: 'bg-red-100 text-red-700',
  pending: 'bg-gray-100 text-gray-700',
}

interface Props {
  policy: Policy
  onDelete: (id: string) => void
}

export default function PolicyCard({ policy, onDelete }: Props) {
  const { t } = useTranslation()

  return (
    <div className="bg-white rounded-xl border border-gray-200 p-5 hover:shadow-md transition-shadow">
      <div className="flex items-start justify-between mb-3">
        <div>
          <h3 className="text-base font-semibold text-gray-900">{policy.name}</h3>
          <p className="text-sm text-gray-500">{policy.insurer}</p>
        </div>
        <span className={`px-2.5 py-0.5 rounded-full text-xs font-medium ${statusColors[policy.status]}`}>
          {t(`policies.statuses.${policy.status}`)}
        </span>
      </div>

      <dl className="grid grid-cols-2 gap-2 text-sm mb-4">
        <div>
          <dt className="text-gray-500">{t('policies.type')}</dt>
          <dd className="font-medium text-gray-900">{t(`policies.types.${policy.policy_type}`)}</dd>
        </div>
        <div>
          <dt className="text-gray-500">{t('policies.renewalDate')}</dt>
          <dd className="font-medium text-gray-900">
            {new Date(policy.renewal_date).toLocaleDateString('he-IL')}
          </dd>
        </div>
        <div>
          <dt className="text-gray-500">{t('policies.premium')}</dt>
          <dd className="font-medium text-gray-900">
            {t('common.currency')}{Number(policy.premium_amount).toLocaleString('he-IL')}
          </dd>
        </div>
        <div>
          <dt className="text-gray-500">{t('policies.policyNumber')}</dt>
          <dd className="font-medium text-gray-900">{policy.policy_number}</dd>
        </div>
      </dl>

      <div className="flex gap-2">
        <Link
          to={`/policies/${policy.id}`}
          className="flex-1 text-center text-sm bg-blue-600 hover:bg-blue-700 text-white py-1.5 px-3 rounded-lg font-medium"
        >
          {t('forms.edit')}
        </Link>
        <button
          onClick={() => onDelete(policy.id)}
          className="text-sm text-red-600 hover:text-red-800 py-1.5 px-3 font-medium"
        >
          {t('forms.delete')}
        </button>
      </div>
    </div>
  )
}
