'use client'

import { LogOut, User } from 'lucide-react'
import { useEffect, useState } from 'react'

import AppGrid from '@/components/AppGrid'
import { DASHBOARD } from '@/api/endpoints'
import Sidebar from '@/components/Sidebar'
import StatsGrid from '@/components/StatsGrid'
import { useAuth } from '@/contexts/AuthContext'
import { useRouter } from 'next/navigation'

interface DashboardApp {
  id: number
  name: string
  description: string
  icon: string
  url: string
  color: string
}

interface DashboardStats {
  total_users: number
  active_sessions: number
  revenue: number
  growth: number
}

export default function DashboardPage() {
  const { user, logout, isAuthenticated, loading } = useAuth()
  const router = useRouter()
  const [apps, setApps] = useState<DashboardApp[]>([])
  const [stats, setStats] = useState<DashboardStats | null>(null)
  const [loadingData, setLoadingData] = useState(true)

  useEffect(() => {
    if (!loading && !isAuthenticated) {
      router.push('/login')
    }
  }, [isAuthenticated, loading, router])

  useEffect(() => {
    const fetchDashboardData = async () => {
      if (!isAuthenticated) return

      try {
        const token = document.cookie
          .split('; ')
          .find((row) => row.startsWith('token='))
          ?.split('=')[1]

        const [appsResponse, statsResponse] = await Promise.all([
          fetch(`${process.env.NEXT_PUBLIC_API_URL}${DASHBOARD.BASE}/apps`, {
            headers: { Authorization: `Bearer ${token}` },
          }),
          fetch(`${process.env.NEXT_PUBLIC_API_URL}${DASHBOARD.BASE}/stats`, {
            headers: { Authorization: `Bearer ${token}` },
          }),
        ])

        if (appsResponse.ok && statsResponse.ok) {
          const appsData = await appsResponse.json()
          const statsData = await statsResponse.json()
          setApps(appsData.apps)
          setStats(statsData.stats)
        }
      } catch (error) {
        console.error('Failed to fetch dashboard data:', error)
      } finally {
        setLoadingData(false)
      }
    }

    fetchDashboardData()
  }, [isAuthenticated])

  if (loading || !isAuthenticated) {
    return (
      <div className='min-h-screen flex items-center justify-center'>
        <div className='text-center'>
          <div className='animate-spin rounded-full h-32 w-32 border-b-2 border-blue-600 mx-auto'></div>
          <p className='mt-4 text-gray-600'>Loading...</p>
        </div>
      </div>
    )
  }

  return (
    <div className='min-h-screen bg-gray-50 flex'>
      {/* Sidebar */}
      <Sidebar />

      {/* Main Content */}
      <div className='flex-1 flex flex-col'>
        {/* Header */}
        <header className='bg-white shadow-sm border-b border-gray-200'>
          <div className='px-6 py-4 flex items-center justify-between'>
            <div>
              <h1 className='text-2xl font-bold text-gray-900'>Dashboard</h1>
              <p className='text-sm text-gray-600'>
                Welcome back, {user?.full_name || user?.username}!
              </p>
            </div>
            <div className='flex items-center space-x-4'>
              <div className='flex items-center space-x-2 text-sm text-gray-600'>
                <User className='h-4 w-4' />
                <span>{user?.username}</span>
              </div>
              <button
                onClick={logout}
                className='flex items-center space-x-2 px-3 py-2 text-sm text-red-600 hover:text-red-700 hover:bg-red-50 rounded-lg transition-colors'
              >
                <LogOut className='h-4 w-4' />
                <span>Logout</span>
              </button>
            </div>
          </div>
        </header>

        {/* Dashboard Content */}
        <main className='flex-1 p-6'>
          {/* Stats Section */}
          {stats && <StatsGrid stats={stats} />}

          {/* Apps Section */}
          <div className='mt-8'>
            <h2 className='text-lg font-semibold text-gray-900 mb-4'>
              Your Applications
            </h2>
            {loadingData ? (
              <div className='text-center py-8'>
                <div className='animate-spin rounded-full h-8 w-8 border-b-2 border-blue-600 mx-auto'></div>
                <p className='mt-2 text-gray-600'>Loading apps...</p>
              </div>
            ) : (
              <AppGrid apps={apps} />
            )}
          </div>
        </main>
      </div>
    </div>
  )
}
