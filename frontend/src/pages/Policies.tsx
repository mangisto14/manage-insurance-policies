import { useState } from 'react'
import { useTranslation } from 'react-i18next'
import { useQuery, useMutation, useQueryClient } from '@tanstack/react-query'
import { policiesApi, type Policy, type PolicyCreate } from '../api/client'
import PolicyList from '../components/PolicyList'

const POLICY_TYPES = ['car', 'health', 'home', 'life'] as const
const POLICY_STATUSES = ['active', 'expired', 'pending'] as const

function AddPolicyModal({ onClose }: { onClose: () => void }) {
  const { t } = useTranslation()
  const queryClient = useQueryClient()

  const [form, setForm] = useState<PolicyCreate>({
    name: '',
    policy_number: '',
    policy_type: 'car',
    insurer: '',
    renewal_date: '',
    premium_amount: '',
    status: 'active',
  } as unknown as PolicyCreate)

  const mutation = useMutation({
    mutationFn: policiesApi.create,
    onSuccess: () => {
      void queryClient.invalidateQueries({ queryKey: ['policies'] })
      onClose()
    },
  })

  const handleSubmit = (e: React.FormEvent) => {
    e.preventDefault()
    mutation.mutate(form)
  }

  return (
    <div className="fixed inset-0 bg-black/40 flex items-center justify-center z-50 p-4">
      <div className="bg-white rounded-2xl shadow-xl w-full max-w-lg p-6">
        <h2 className="text-xl font-bold text-gray-900 mb-6">{t('policies.addPolicy')}</h2>
        <form onSubmit={handleSubmit} className="space-y-4">
          <div className="grid grid-cols-2 gap-4">
            <div>
              <label className="block text-sm font-medium text-gray-700 mb-1">
                {t('policies.name')} *
              </label>
              <input
                required
                className="w-full border border-gray-300 rounded-lg px-3 py-2 text-sm focus:ring-2 focus:ring-blue-500 focus:border-transparent"
                value={form.name}
                onChange={(e) => setForm({ ...form, name: e.target.value })}
              />
            </div>
            <div>
              <label className="block text-sm font-medium text-gray-700 mb-1">
                {t('policies.policyNumber')} *
              </label>
              <input
                required
                className="w-full border border-gray-300 rounded-lg px-3 py-2 text-sm focus:ring-2 focus:ring-blue-500 focus:border-transparent"
                value={form.policy_number}
                onChange={(e) => setForm({ ...form, policy_number: e.target.value })}
              />
            </div>
          </div>

          <div className="grid grid-cols-2 gap-4">
            <div>
              <label className="block text-sm font-medium text-gray-700 mb-1">
                {t('policies.type')} *
              </label>
              <select
                required
                className="w-full border border-gray-300 rounded-lg px-3 py-2 text-sm focus:ring-2 focus:ring-blue-500"
                value={form.policy_type}
                onChange={(e) =>
                  setForm({ ...form, policy_type: e.target.value as Policy['policy_type'] })
                }
              >
                {POLICY_TYPES.map((type) => (
                  <option key={type} value={type}>
                    {t(`policies.types.${type}`)}
                  </option>
                ))}
              </select>
            </div>
            <div>
              <label className="block text-sm font-medium text-gray-700 mb-1">
                {t('policies.status')} *
              </label>
              <select
                required
                className="w-full border border-gray-300 rounded-lg px-3 py-2 text-sm focus:ring-2 focus:ring-blue-500"
                value={form.status}
                onChange={(e) =>
                  setForm({ ...form, status: e.target.value as Policy['status'] })
                }
              >
                {POLICY_STATUSES.map((s) => (
                  <option key={s} value={s}>
                    {t(`policies.statuses.${s}`)}
                  </option>
                ))}
              </select>
            </div>
          </div>

          <div>
            <label className="block text-sm font-medium text-gray-700 mb-1">
              {t('policies.insurer')} *
            </label>
            <input
              required
              className="w-full border border-gray-300 rounded-lg px-3 py-2 text-sm focus:ring-2 focus:ring-blue-500"
              value={form.insurer}
              onChange={(e) => setForm({ ...form, insurer: e.target.value })}
            />
          </div>

          <div className="grid grid-cols-2 gap-4">
            <div>
              <label className="block text-sm font-medium text-gray-700 mb-1">
                {t('policies.renewalDate')} *
              </label>
              <input
                required
                type="date"
                className="w-full border border-gray-300 rounded-lg px-3 py-2 text-sm focus:ring-2 focus:ring-blue-500"
                value={form.renewal_date as unknown as string}
                onChange={(e) =>
                  setForm({ ...form, renewal_date: e.target.value as unknown as string })
                }
              />
            </div>
            <div>
              <label className="block text-sm font-medium text-gray-700 mb-1">
                {t('policies.premium')} *
              </label>
              <input
                required
                type="number"
                min="0"
                step="0.01"
                className="w-full border border-gray-300 rounded-lg px-3 py-2 text-sm focus:ring-2 focus:ring-blue-500"
                value={form.premium_amount as unknown as string}
                onChange={(e) =>
                  setForm({ ...form, premium_amount: e.target.value as unknown as string })
                }
              />
            </div>
          </div>

          {mutation.isError && (
            <p className="text-sm text-red-600">{t('errors.serverError')}</p>
          )}

          <div className="flex gap-3 pt-2">
            <button
              type="submit"
              disabled={mutation.isPending}
              className="flex-1 bg-blue-600 hover:bg-blue-700 disabled:opacity-50 text-white py-2 px-4 rounded-lg font-medium text-sm"
            >
              {mutation.isPending ? t('common.loading') : t('forms.save')}
            </button>
            <button
              type="button"
              onClick={onClose}
              className="px-4 py-2 text-sm text-gray-700 border border-gray-300 rounded-lg hover:bg-gray-50"
            >
              {t('forms.cancel')}
            </button>
          </div>
        </form>
      </div>
    </div>
  )
}

export default function Policies() {
  const { t } = useTranslation()
  const [showAdd, setShowAdd] = useState(false)

  const { data: policies = [], isLoading } = useQuery<Policy[]>({
    queryKey: ['policies'],
    queryFn: policiesApi.list,
  })

  return (
    <div>
      <div className="flex items-center justify-between mb-6">
        <h1 className="text-2xl font-bold text-gray-900">{t('policies.title')}</h1>
        <button
          onClick={() => setShowAdd(true)}
          className="bg-blue-600 hover:bg-blue-700 text-white px-4 py-2 rounded-lg text-sm font-medium"
        >
          {t('policies.addPolicy')}
        </button>
      </div>

      {isLoading ? (
        <p className="text-gray-500">{t('common.loading')}</p>
      ) : (
        <PolicyList policies={policies} />
      )}

      {showAdd && <AddPolicyModal onClose={() => setShowAdd(false)} />}
    </div>
  )
}
