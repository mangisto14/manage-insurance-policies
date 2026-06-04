import { useTranslation } from 'react-i18next'
import { useMutation, useQueryClient } from '@tanstack/react-query'
import { tasksApi, type Task } from '../api/client'

const taskTypeColors: Record<string, string> = {
  renewal: 'bg-yellow-100 text-yellow-800',
  review: 'bg-blue-100 text-blue-800',
  followup: 'bg-purple-100 text-purple-800',
}

interface Props {
  tasks: Task[]
}

export default function TaskList({ tasks }: Props) {
  const { t } = useTranslation()
  const queryClient = useQueryClient()

  const mutation = useMutation({
    mutationFn: ({ id, status }: { id: string; status: string }) => tasksApi.update(id, status),
    onSuccess: () => {
      void queryClient.invalidateQueries({ queryKey: ['tasks'] })
    },
  })

  return (
    <div className="bg-white rounded-xl border border-gray-200 p-6">
      <h2 className="text-lg font-semibold text-gray-900 mb-4">{t('dashboard.openTasks')}</h2>
      {tasks.length === 0 ? (
        <p className="text-gray-500 text-sm">{t('tasks.noTasks')}</p>
      ) : (
        <ul className="space-y-3">
          {tasks.map((task) => (
            <li key={task.id} className="flex items-start justify-between gap-3">
              <div className="flex-1 min-w-0">
                <p className="text-sm font-medium text-gray-900 truncate">{task.title}</p>
                <span
                  className={`inline-block mt-1 px-2 py-0.5 rounded text-xs font-medium ${taskTypeColors[task.task_type] ?? 'bg-gray-100 text-gray-700'}`}
                >
                  {t(`tasks.types.${task.task_type}`)}
                </span>
              </div>
              <button
                onClick={() => mutation.mutate({ id: task.id, status: 'done' })}
                className="text-xs text-green-600 hover:text-green-800 font-medium shrink-0"
              >
                {t('tasks.markDone')}
              </button>
            </li>
          ))}
        </ul>
      )}
    </div>
  )
}
