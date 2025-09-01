'use client'

import { ArrowRight, CheckCircle, Users, Zap } from 'lucide-react'
import { useEffect, useState } from 'react'

import Link from 'next/link'

export default function HomePage() {
  return (
    <div className='min-h-screen bg-gradient-to-br from-blue-50 to-indigo-100'>
      {/* Navigation */}
      <nav className='bg-white shadow-sm'>
        <div className='max-w-7xl mx-auto px-4 sm:px-6 lg:px-8'>
          <div className='flex justify-between h-16'>
            <div className='flex items-center'>
              <h1 className='text-xl font-bold text-gray-900'>Next Python</h1>
            </div>
            <div className='flex items-center space-x-4'>
              <Link
                href='/login'
                className='text-gray-700 hover:text-gray-900 px-3 py-2 rounded-md text-sm font-medium'
              >
                Login
              </Link>
              <Link href='/register' className='btn-primary'>
                Get Started
              </Link>
            </div>
          </div>
        </div>
      </nav>

      {/* Hero Section */}
      <div className='max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 pt-20 pb-16'>
        <div className='text-center'>
          <h1 className='text-4xl tracking-tight font-extrabold text-gray-900 sm:text-5xl md:text-6xl'>
            <span className='block'>Welcome to</span>
            <span className='block text-blue-600'>Next Python</span>
          </h1>
          <p className='mt-3 max-w-md mx-auto text-base text-gray-500 sm:text-lg md:mt-5 md:text-xl md:max-w-3xl'>
            A modern full-stack application built with Next.js and Python
            FastAPI. Experience seamless authentication and powerful dashboard
            features.
          </p>
          <div className='mt-5 max-w-md mx-auto sm:flex sm:justify-center md:mt-8'>
            <div className='rounded-md shadow'>
              <Link
                href='/register'
                className='w-full flex items-center justify-center px-8 py-3 border border-transparent text-base font-medium rounded-md text-white bg-blue-600 hover:bg-blue-700 md:py-4 md:text-lg md:px-10'
              >
                Get Started
                <ArrowRight className='ml-2 h-5 w-5' />
              </Link>
            </div>
            <div className='mt-3 rounded-md shadow sm:mt-0 sm:ml-3'>
              <Link
                href='/login'
                className='w-full flex items-center justify-center px-8 py-3 border border-transparent text-base font-medium rounded-md text-blue-600 bg-white hover:bg-gray-50 md:py-4 md:text-lg md:px-10'
              >
                Login
              </Link>
            </div>
          </div>
        </div>
      </div>

      {/* Features Section */}
      <div className='py-12 bg-white'>
        <div className='max-w-7xl mx-auto px-4 sm:px-6 lg:px-8'>
          <div className='lg:text-center'>
            <h2 className='text-base text-blue-600 font-semibold tracking-wide uppercase'>
              Features
            </h2>
            <p className='mt-2 text-3xl leading-8 font-extrabold tracking-tight text-gray-900 sm:text-4xl'>
              Everything you need to get started
            </p>
          </div>

          <div className='mt-10'>
            <div className='space-y-10 md:space-y-0 md:grid md:grid-cols-3 md:gap-x-8 md:gap-y-10'>
              <div className='relative'>
                <div className='absolute flex items-center justify-center h-12 w-12 rounded-md bg-blue-500 text-white'>
                  <CheckCircle className='h-6 w-6' />
                </div>
                <p className='ml-16 text-lg leading-6 font-medium text-gray-900'>
                  Secure Authentication
                </p>
                <p className='mt-2 ml-16 text-base text-gray-500'>
                  JWT-based authentication system with secure login and
                  registration.
                </p>
              </div>

              <div className='relative'>
                <div className='absolute flex items-center justify-center h-12 w-12 rounded-md bg-blue-500 text-white'>
                  <Users className='h-6 w-6' />
                </div>
                <p className='ml-16 text-lg leading-6 font-medium text-gray-900'>
                  User Management
                </p>
                <p className='mt-2 ml-16 text-base text-gray-500'>
                  Complete user management system with profile and dashboard
                  access.
                </p>
              </div>

              <div className='relative'>
                <div className='absolute flex items-center justify-center h-12 w-12 rounded-md bg-blue-500 text-white'>
                  <Zap className='h-6 w-6' />
                </div>
                <p className='ml-16 text-lg leading-6 font-medium text-gray-900'>
                  Modern Stack
                </p>
                <p className='mt-2 ml-16 text-base text-gray-500'>
                  Built with Next.js, Tailwind CSS, and Python FastAPI for
                  optimal performance.
                </p>
              </div>
            </div>
          </div>
        </div>
      </div>

      {/* Footer */}
      <footer className='bg-gray-800'>
        <div className='max-w-7xl mx-auto py-12 px-4 sm:px-6 lg:px-8'>
          <div className='text-center'>
            <p className='text-gray-400 text-sm'>
              © 2025 Next Python. Built with ❤️ using Next.js and FastAPI.
            </p>
          </div>
        </div>
      </footer>
    </div>
  )
}
