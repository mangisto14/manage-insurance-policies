import { BrowserRouter, NavLink, Route, Routes } from 'react-router-dom'
import { useTranslation } from 'react-i18next'
import Home from './pages/Home'
import Policies from './pages/Policies'
import PolicyDetail from './pages/PolicyDetail'

const navClass = ({ isActive }: { isActive: boolean }) =>
  isActive
    ? 'border-blue-600 text-gray-900 inline-flex items-center px-1 pt-1 border-b-2 text-sm font-medium'
    : 'border-transparent text-gray-500 hover:text-gray-700 hover:border-gray-300 inline-flex items-center px-1 pt-1 border-b-2 text-sm font-medium'

export default function App() {
  const { t } = useTranslation()

  return (
    <BrowserRouter>
      <div className="min-h-screen bg-gray-50" dir="rtl">
        <nav className="bg-white shadow-sm border-b border-gray-200">
          <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
            <div className="flex justify-between h-16">
              <div className="flex items-center gap-8">
                <span className="text-xl font-bold text-blue-600">{t('app.title')}</span>
                <div className="flex gap-6">
                  <NavLink to="/" className={navClass} end>
                    {t('nav.dashboard')}
                  </NavLink>
                  <NavLink to="/policies" className={navClass}>
                    {t('nav.policies')}
                  </NavLink>
                </div>
              </div>
            </div>
          </div>
        </nav>

        <main className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
          <Routes>
            <Route path="/" element={<Home />} />
            <Route path="/policies" element={<Policies />} />
            <Route path="/policies/:id" element={<PolicyDetail />} />
          </Routes>
        </main>
      </div>
    </BrowserRouter>
  )
}
