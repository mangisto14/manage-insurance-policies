import { useState } from 'react'
import { useParams, useNavigate } from 'react-router-dom'
import { useTranslation } from 'react-i18next'
import { useQuery, useMutation, useQueryClient } from '@tanstack/react-query'
import { policiesApi, tasksApi, analysisApi, type Task, type Analysis } from '../api/client'

export default function PolicyDetail() {
  const { id } = useParams<{ id: string }>()
  const navigate = useNavigate()
  const { t } = useTranslation()
  const queryClient = useQueryClient()

  const [analysisText, setAnalysisText] = useState('')
  const [activeTab, setActiveTab] = useState<'tasks' | 'analysis'>('tasks')

  const { data: policy, isLoading } = useQuery({
    queryKey: ['policies', id],
    queryFn: () => policiesApi.get(id!),
    enabled: !!id,
  })

  const { data: tasks = [] } = useQuery<Task[]>({
    queryKey: ['tasks', id],
    queryFn: () => tasksApi.list(id),
    enabled: !!id,
  })

  const { data: analyses = [] } = useQuery<Analysis[]>({
    queryKey: ['analyses', id],
    queryFn: () => analysisApi.list(id!),
    enabled: !!id,
  })

  const analyzeMutation = useMutation({
    mutationFn: () => analysisApi.analyze(id!, analysisText),
    onSuccess: () => {
      void queryClient.invalidateQueries({ queryKey: ['analyses', id] })
      void queryClient.invalidateQueries({ queryKey: ['tasks', id] })
      setAnalysisText('')
    },
  })

  const taskMutation = useMutation({
    mutationFn: ({ taskId, status }: { taskId: string; status: string }) =>
      tasksApi.update(taskId, status),
    onSuccess: () => {
      void queryClient.invalidateQueries({ queryKey: ['tasks', id] })
    },
  })

  if (isLoading) return <p className="text-gray-500">{t('common.loading')}</p>
  if (!policy) {
    navigate('/policies')
    return null
  }

  const latestAnalysis = analyses[analyses.length - 1]

  return (
    <div className="max-w-3xl">
      <button
        onClick={() => navigate('/policies')}
        className="text-sm text-blue-600 hover:text-blue-800 mb-4 flex items-center gap-1"
      >
        → {t('nav.policies')}
      </button>

      <div className="bg-white rounded-xl border border-gray-200 p-6 mb-6">
        <div className="flex items-start justify-between">
          <div>
            <h1 className="text-2xl font-bold text-gray-900">{policy.name}</h1>
            <p className="text-gray-500 mt-1">{policy.insurer} · {policy.policy_number}</p>
          </div>
          <span className="px-3 py-1 rounded-full text-sm font-medium bg-green-100 text-green-700">
            {t(`policies.statuses.${policy.status}`)}
          </span>
        </div>
        <dl className="grid grid-cols-3 gap-4 mt-4 text-sm">
          <div>
            <dt className="text-gray-500">{t('policies.type')}</dt>
            <dd className="font-medium">{t(`policies.types.${policy.policy_type}`)}</dd>
          </div>
          <div>
            <dt className="text-gray-500">{t('policies.renewalDate')}</dt>
            <dd className="font-medium">
              {new Date(policy.renewal_date).toLocaleDateString('he-IL')}
            </dd>
          </div>
          <div>
            <dt className="text-gray-500">{t('policies.premium')}</dt>
            <dd className="font-medium">
              {t('common.currency')}{Number(policy.premium_amount).toLocaleString('he-IL')}
            </dd>
          </div>
        </dl>
      </div>

      <div className="mb-6">
        <div className="flex gap-4 border-b border-gray-200 mb-4">
          {(['tasks', 'analysis'] as const).map((tab) => (
            <button
              key={tab}
              onClick={() => setActiveTab(tab)}
              className={`pb-2 text-sm font-medium border-b-2 -mb-px transition-colors ${
                activeTab === tab
                  ? 'border-blue-600 text-blue-600'
                  : 'border-transparent text-gray-500 hover:text-gray-700'
              }`}
            >
              {tab === 'tasks' ? t('nav.tasks') : t('analysis.title')}
            </button>
          ))}
        </div>

        {activeTab === 'tasks' && (
          <div className="space-y-3">
            {tasks.length === 0 && (
              <p className="text-gray-500 text-sm">{t('tasks.noTasks')}</p>
            )}
            {tasks.map((task) => (
              <div
                key={task.id}
                className="bg-white border border-gray-200 rounded-lg p-4 flex items-start justify-between"
              >
                <div>
                  <p className="font-medium text-gray-900 text-sm">{task.title}</p>
                  {task.description && (
                    <p className="text-gray-500 text-xs mt-1">{task.description}</p>
                  )}
                </div>
                {task.status === 'open' && (
                  <button
                    onClick={() => taskMutation.mutate({ taskId: task.id, status: 'done' })}
                    className="text-xs text-green-600 hover:text-green-800 font-medium shrink-0 mr-2"
                  >
                    {t('tasks.markDone')}
                  </button>
                )}
              </div>
            ))}
          </div>
        )}

        {activeTab === 'analysis' && (
          <div className="space-y-4">
            <div>
              <label className="block text-sm font-medium text-gray-700 mb-2">
                {t('analysis.inputLabel')}
              </label>
              <textarea
                rows={6}
                className="w-full border border-gray-300 rounded-lg px-3 py-2 text-sm focus:ring-2 focus:ring-blue-500"
                placeholder={t('analysis.inputPlaceholder')}
                value={analysisText}
                onChange={(e) => setAnalysisText(e.target.value)}
              />
              <button
                onClick={() => analyzeMutation.mutate()}
                disabled={!analysisText.trim() || analyzeMutation.isPending}
                className="mt-2 bg-blue-600 hover:bg-blue-700 disabled:opacity-50 text-white px-4 py-2 rounded-lg text-sm font-medium"
              >
                {analyzeMutation.isPending ? t('analysis.analyzing') : t('analysis.submit')}
              </button>
            </div>

            {latestAnalysis && (
              <div className="bg-gray-50 rounded-xl border border-gray-200 p-5 space-y-3 text-sm">
                <div>
                  <span className="font-medium text-gray-700">{t('analysis.results.policyType')}: </span>
                  <span>{latestAnalysis.result_json.policy_type}</span>
                </div>
                {latestAnalysis.result_json.renewal_date && (
                  <div>
                    <span className="font-medium text-gray-700">{t('analysis.results.renewalDate')}: </span>
                    <span>{latestAnalysis.result_json.renewal_date}</span>
                  </div>
                )}
                {latestAnalysis.result_json.recommendations?.length > 0 && (
                  <div>
                    <p className="font-medium text-gray-700 mb-1">{t('analysis.results.recommendations')}:</p>
                    <ul className="list-disc list-inside space-y-1 text-gray-600">
                      {latestAnalysis.result_json.recommendations.map((rec, i) => (
                        <li key={i}>{rec}</li>
                      ))}
                    </ul>
                  </div>
                )}
                {latestAnalysis.result_json.potential_duplicates?.length > 0 && (
                  <div>
                    <p className="font-medium text-gray-700 mb-1">{t('analysis.results.duplicates')}:</p>
                    <ul className="list-disc list-inside space-y-1 text-yellow-700">
                      {latestAnalysis.result_json.potential_duplicates.map((dup, i) => (
                        <li key={i}>{dup}</li>
                      ))}
                    </ul>
                  </div>
                )}
              </div>
            )}
          </div>
        )}
      </div>
    </div>
  )
}
