import { useTranslation } from 'react-i18next'
import { useMutation, useQueryClient } from '@tanstack/react-query'
import { policiesApi, type Policy } from '../api/client'
import PolicyCard from './PolicyCard'

interface Props {
  policies: Policy[]
}

export default function PolicyList({ policies }: Props) {
  const { t } = useTranslation()
  const queryClient = useQueryClient()

  const deleteMutation = useMutation({
    mutationFn: policiesApi.delete,
    onSuccess: () => {
      void queryClient.invalidateQueries({ queryKey: ['policies'] })
    },
  })

  if (policies.length === 0) {
    return (
      <div className="text-center py-16 text-gray-500">
        <p className="text-lg">{t('policies.noPolicies')}</p>
      </div>
    )
  }

  return (
    <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-4">
      {policies.map((policy) => (
        <PolicyCard
          key={policy.id}
          policy={policy}
          onDelete={(id) => deleteMutation.mutate(id)}
        />
      ))}
    </div>
  )
}
