'use client'

import {
  BarChart3,
  CreditCard,
  FileText,
  Headphones,
  Home,
  Settings,
  Users,
} from 'lucide-react'
import { DASHBOARD, USERS } from '@/api/endpoints'

const sidebarItems = [
  { name: 'Dashboard', icon: Home, href: DASHBOARD.BASE, active: true },
  { name: 'Analytics', icon: BarChart3, href: '/analytics' },
  { name: 'Users', icon: Users, href: USERS.BASE },
  { name: 'Reports', icon: FileText, href: '/reports' },
  { name: 'Billing', icon: CreditCard, href: '/billing' },
  { name: 'Support', icon: Headphones, href: '/support' },
  { name: 'Settings', icon: Settings, href: '/settings' },
]

export default function Sidebar() {
  return (
    <div className='w-64 bg-white shadow-sm border-r border-gray-200'>
      <div className='p-6'>
        <h2 className='text-xl font-bold text-gray-900'>Next Python</h2>
      </div>

      <nav className='mt-6'>
        <div className='px-3 space-y-1'>
          {sidebarItems.map((item) => {
            const Icon = item.icon
            return (
              <a
                key={item.name}
                href={item.href}
                className={`
                  group flex items-center px-3 py-2 text-sm font-medium rounded-lg transition-colors
                  ${
                    item.active
                      ? 'bg-blue-50 text-blue-700 border-r-2 border-blue-700'
                      : 'text-gray-700 hover:text-gray-900 hover:bg-gray-50'
                  }
                `}
              >
                <Icon
                  className={`
                    mr-3 h-5 w-5 flex-shrink-0
                    ${
                      item.active
                        ? 'text-blue-500'
                        : 'text-gray-400 group-hover:text-gray-500'
                    }
                  `}
                />
                {item.name}
              </a>
            )
          })}
        </div>
      </nav>
    </div>
  )
}
