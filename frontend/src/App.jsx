import React from 'react';
import { BrowserRouter as Router, Routes, Route, Navigate } from 'react-router-dom';
import { AuthProvider, useAuth } from './context/AuthContext';

// Public Pages
import LandingPage from './pages/LandingPage';
import Login from './pages/Login';
import Register from './pages/Register';

// Protected Components
import DashboardLayout from './components/DashboardLayout';
import Dashboard from './pages/Dashboard';
import Journal from './pages/Journal';
import Trends from './pages/Trends';
import Chat from './pages/Chat';
import Recommendations from './pages/Recommendations';
import Monitoring from './pages/Monitoring';

// Protected Route Wrapper
const ProtectedRoute = ({ children }) => {
    const { user, loading } = useAuth();

    if (loading) return <div className="min-h-screen flex items-center justify-center text-primary-600 font-medium">Loading session...</div>;

    if (!user) {
        return <Navigate to="/login" replace />;
    }

    return children;
};

function App() {
    return (
        <Router>
            <AuthProvider>
                <Routes>
                    {/* Public Routes */}
                    <Route path="/" element={<LandingPage />} />
                    <Route path="/login" element={<Login />} />
                    <Route path="/register" element={<Register />} />

                    {/* Protected Dashboard Routes */}
                    <Route path="/" element={
                        <ProtectedRoute>
                            <DashboardLayout />
                        </ProtectedRoute>
                    }>
                        <Route path="dashboard" element={<Dashboard />} />
                        <Route path="journal" element={<Journal />} />
                        <Route path="trends" element={<Trends />} />
                        <Route path="recommendations" element={<Recommendations />} />
                        <Route path="chat" element={<Chat />} />
                        <Route path="monitoring" element={<Monitoring />} />
                    </Route>


                    {/* Fallback */}
                    <Route path="*" element={<Navigate to="/" replace />} />
                </Routes>
            </AuthProvider>
        </Router>
    );
}

export default App;
