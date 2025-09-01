'use client'

interface DashboardApp {
  id: number
  name: string
  description: string
  icon: string
  url: string
  color: string
}

interface AppGridProps {
  apps: DashboardApp[]
}

export default function AppGrid({ apps }: AppGridProps) {
  return (
    <div className='grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6'>
      {apps.map((app) => (
        <div
          key={app.id}
          className='bg-white rounded-lg shadow-sm border border-gray-200 p-6 hover:shadow-md transition-shadow cursor-pointer'
        >
          <div className='flex items-center'>
            <div
              className={`w-12 h-12 rounded-lg ${app.color} flex items-center justify-center text-white text-xl`}
            >
              {app.icon}
            </div>
            <div className='ml-4'>
              <h3 className='text-lg font-semibold text-gray-900'>
                {app.name}
              </h3>
              <p className='text-sm text-gray-600'>{app.description}</p>
            </div>
          </div>
        </div>
      ))}
    </div>
  )
}
