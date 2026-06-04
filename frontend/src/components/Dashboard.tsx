import { useTranslation } from 'react-i18next'
import { useQuery } from '@tanstack/react-query'
import { policiesApi, tasksApi, type Policy, type Task } from '../api/client'
import RenewalWidget from './RenewalWidget'
import TaskList from './TaskList'

interface StatCardProps {
  title: string
  value: number
  color: 'blue' | 'yellow' | 'green'
}

function StatCard({ title, value, color }: StatCardProps) {
  const colors = {
    blue: 'bg-blue-50 text-blue-700 border-blue-200',
    yellow: 'bg-yellow-50 text-yellow-700 border-yellow-200',
    green: 'bg-green-50 text-green-700 border-green-200',
  }

  return (
    <div className={`rounded-xl border p-6 ${colors[color]}`}>
      <p className="text-sm font-medium opacity-75">{title}</p>
      <p className="mt-2 text-4xl font-bold">{value}</p>
    </div>
  )
}

export default function Dashboard() {
  const { t } = useTranslation()

  const { data: policies = [] } = useQuery<Policy[]>({
    queryKey: ['policies'],
    queryFn: policiesApi.list,
  })

  const { data: tasks = [] } = useQuery<Task[]>({
    queryKey: ['tasks'],
    queryFn: () => tasksApi.list(),
  })

  const activePolicies = policies.filter((p) => p.status === 'active')
  const openTasks = tasks.filter((t) => t.status === 'open')

  const today = new Date()
  const thirtyDaysFromNow = new Date(today.getTime() + 30 * 24 * 60 * 60 * 1000)
  const upcomingRenewals = policies.filter((p) => {
    const renewal = new Date(p.renewal_date)
    return renewal >= today && renewal <= thirtyDaysFromNow
  })

  return (
    <div>
      <h1 className="text-2xl font-bold text-gray-900 mb-6">{t('nav.dashboard')}</h1>

      <div className="grid grid-cols-1 sm:grid-cols-3 gap-6 mb-8">
        <StatCard title={t('dashboard.activePolicies')} value={activePolicies.length} color="blue" />
        <StatCard
          title={t('dashboard.upcomingRenewals')}
          value={upcomingRenewals.length}
          color="yellow"
        />
        <StatCard title={t('dashboard.openTasks')} value={openTasks.length} color="green" />
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
        <RenewalWidget renewals={upcomingRenewals} />
        <TaskList tasks={openTasks.slice(0, 5)} />
      </div>
    </div>
  )
}
