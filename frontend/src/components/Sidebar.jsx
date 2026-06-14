import React from 'react';
import { NavLink, useNavigate } from 'react-router-dom';
import { useAuth } from '../context/AuthContext';
import {
    LayoutDashboard,
    BookHeart,
    LineChart,
    MessageCircle,
    Lightbulb,
    LogOut,
    Brain,
    Activity
} from 'lucide-react';

const Sidebar = () => {
    const { logout } = useAuth();
    const navigate = useNavigate();

    const handleLogout = () => {
        logout();
        navigate('/login');
    };

    const navItems = [
        { icon: <LayoutDashboard size={20} />, label: 'Dashboard', path: '/dashboard' },
        { icon: <BookHeart size={20} />, label: 'Journal', path: '/journal' },
        { icon: <LineChart size={20} />, label: 'Mood Trends', path: '/trends' },
        { icon: <Lightbulb size={20} />, label: 'Recommendations', path: '/recommendations' },
        { icon: <MessageCircle size={20} />, label: 'AI Companion', path: '/chat' },
        { icon: <Activity size={20} />, label: 'System Status', path: '/monitoring' },
    ];


    return (
        <aside className="w-64 bg-white border-r border-gray-100 flex flex-col h-screen sticky top-0">
            <div className="p-6 flex items-center gap-2 text-primary-600 font-bold text-2xl">
                <Brain className="w-8 h-8" />
                <span>MindPal</span>
            </div>

            <nav className="flex-1 px-4 space-y-2 mt-4">
                {navItems.map((item) => (
                    <NavLink
                        key={item.path}
                        to={item.path}
                        className={({ isActive }) =>
                            `flex items-center gap-3 px-4 py-3 rounded-xl transition-all duration-200 ${isActive
                                ? 'bg-primary-50 text-primary-600 font-medium'
                                : 'text-gray-500 hover:bg-gray-50 hover:text-gray-700'
                            }`
                        }
                    >
                        {item.icon}
                        <span>{item.label}</span>
                    </NavLink>
                ))}
            </nav>

            <div className="p-4 border-t border-gray-100">
                <button
                    onClick={handleLogout}
                    className="flex items-center gap-3 px-4 py-3 w-full text-left text-red-500 hover:bg-red-50 rounded-xl transition-colors"
                >
                    <LogOut size={20} />
                    <span>Logout</span>
                </button>
            </div>
        </aside>
    );
};

export default Sidebar;
