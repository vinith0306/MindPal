import React from 'react';
import { Outlet } from 'react-router-dom';
import Sidebar from './Sidebar';
import { useAuth } from '../context/AuthContext';
import Chatbot from './Chatbot';

const DashboardLayout = () => {
    const { user } = useAuth();

    return (
        <div className="flex min-h-screen bg-gray-50">
            <Sidebar />
            <main className="flex-1 p-8 overflow-y-auto">
                <header className="flex justify-between items-center mb-8">
                    <div>
                        <h1 className="text-2xl font-bold text-gray-800">
                            Welcome back, <span className="text-primary-600">{user?.first_name || 'Friend'}</span>
                        </h1>
                        <p className="text-gray-500 text-sm">How are you feeling today?</p>
                    </div>
                    <div className="flex items-center gap-4">
                        <div className="w-10 h-10 rounded-full bg-primary-100 flex items-center justify-center text-primary-600 font-bold">
                            {user?.first_name?.charAt(0) || 'U'}
                        </div>
                    </div>
                </header>
                <Outlet />
            </main>
            <Chatbot />
        </div>
    );
};

export default DashboardLayout;
