'use client'

import React, { createContext, useContext, useEffect, useState } from 'react'

import { AUTH } from '@/api/endpoints'
import Cookies from 'js-cookie'
import axios from 'axios'
import { useRouter } from 'next/navigation'

const API_URL = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000'

interface User {
  id: number
  username: string
  email: string
  full_name?: string
  is_active: boolean
  created_at: string
  updated_at: string
}

interface AuthContextType {
  user: User | null
  loading: boolean
  login: (username: string, password: string) => Promise<void>
  register: (userData: RegisterData) => Promise<void>
  logout: () => void
  isAuthenticated: boolean
}

interface RegisterData {
  username: string
  email: string
  full_name?: string
  password: string
}

const AuthContext = createContext<AuthContextType | undefined>(undefined)

export const useAuth = () => {
  const context = useContext(AuthContext)
  if (context === undefined) {
    throw new Error('useAuth must be used within an AuthProvider')
  }
  return context
}

export const AuthProvider: React.FC<{ children: React.ReactNode }> = ({
  children,
}) => {
  const [user, setUser] = useState<User | null>(null)
  const [loading, setLoading] = useState(true)
  const router = useRouter()

  useEffect(() => {
    const initAuth = async () => {
      const token = Cookies.get('token')
      if (token) {
        try {
          const response = await axios.get(`${API_URL}${AUTH.ME}`, {
            headers: { Authorization: `Bearer ${token}` },
          })
          setUser(response.data)
        } catch (error) {
          Cookies.remove('token')
        }
      }
      setLoading(false)
    }

    initAuth()
  }, [])

  const login = async (username: string, password: string) => {
    try {
      const response = await axios.post(`${API_URL}${AUTH.LOGIN}`, {
        username,
        password,
      })

      const { access_token } = response.data
      Cookies.set('token', access_token, { expires: 7 })

      // Get user data
      const userResponse = await axios.get(`${API_URL}${AUTH.ME}`, {
        headers: { Authorization: `Bearer ${access_token}` },
      })

      setUser(userResponse.data)
    } catch (error) {
      throw new Error('Login failed')
    }
  }

  const register = async (userData: RegisterData) => {
    try {
      // Register user
      await axios.post(`${API_URL}${AUTH.REGISTER}`, userData)

      // Auto login after registration
      await login(userData.username, userData.password)
    } catch (error) {
      throw new Error('Registration failed')
    }
  }

  const logout = () => {
    Cookies.remove('token')
    setUser(null)
    router.push('/')
  }

  const value = {
    user,
    loading,
    login,
    register,
    logout,
    isAuthenticated: !!user,
  }

  return <AuthContext.Provider value={value}>{children}</AuthContext.Provider>
}
