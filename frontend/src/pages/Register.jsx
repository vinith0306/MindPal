import React, { useState } from 'react';
import { Link, useNavigate } from 'react-router-dom';
import { useAuth } from '../context/AuthContext';
import { GoogleLogin } from '@react-oauth/google';
import { Brain, UserPlus, AlertCircle } from 'lucide-react';
import api from '../api/axios';

const Register = () => {
    const [formData, setFormData] = useState({
        first_name: '',
        last_name: '',
        email: '',
        password: '',
        dob: ''
    });
    const [error, setError] = useState('');
    const [isLoading, setIsLoading] = useState(false);

    const { register, login } = useAuth();
    const navigate = useNavigate();

    const handleChange = (e) => {
        setFormData(prev => ({ ...prev, [e.target.name]: e.target.value }));
    };

    const handleSubmit = async (e) => {
        e.preventDefault();
        setError('');

        if (formData.password.length < 6) {
            setError("Password must be at least 6 characters long.");
            return;
        }

        setIsLoading(true);

        try {
            await register(formData);
            // Auto-login after registration or redirect to login
            await login(formData.email, formData.password);
            navigate('/dashboard');
        } catch (err) {
            console.error("Registration error:", err);
            const detail = err.response?.data?.detail;
            if (Array.isArray(detail)) {
                setError(detail.map(e => e.msg).join(', '));
            } else if (typeof detail === 'string') {
                setError(detail);
            } else {
                // Fallback: Show the raw error message to help debugging
                setError(err.message || JSON.stringify(err) || 'Registration failed. Please try again.');
            }
        } finally {
            setIsLoading(false);
        }
    };

    return (
        <div className="min-h-screen bg-gray-50 flex flex-col justify-center py-12 sm:px-6 lg:px-8">
            <div className="sm:mx-auto sm:w-full sm:max-w-md text-center">
                <Link to="/" className="inline-flex items-center gap-2 text-primary-600 font-bold text-3xl">
                    <Brain className="w-10 h-10" />
                    <span>MindPal</span>
                </Link>
                <h2 className="mt-6 text-3xl font-bold tracking-tight text-gray-900">
                    Create Account
                </h2>
                <p className="mt-2 text-sm text-gray-600">
                    Begin your journey to mindfulness
                </p>
            </div>

            <div className="mt-8 sm:mx-auto sm:w-full sm:max-w-md">
                <div className="bg-white py-8 px-4 shadow-xl sm:rounded-2xl sm:px-10 border border-gray-100">
                    <form className="space-y-4" onSubmit={handleSubmit}>

                        {error && (
                            <div className="rounded-lg bg-red-50 p-4 flex items-center gap-3 text-red-700 text-sm">
                                <AlertCircle className="w-5 h-5 flex-shrink-0" />
                                {error}
                            </div>
                        )}

                        <div className="grid grid-cols-2 gap-4">
                            <div>
                                <label className="block text-sm font-medium text-gray-700">First Name</label>
                                <input
                                    name="first_name"
                                    type="text"
                                    required
                                    value={formData.first_name}
                                    onChange={handleChange}
                                    className="input-field mt-1"
                                />
                            </div>
                            <div>
                                <label className="block text-sm font-medium text-gray-700">Last Name</label>
                                <input
                                    name="last_name"
                                    type="text"
                                    required
                                    value={formData.last_name}
                                    onChange={handleChange}
                                    className="input-field mt-1"
                                />
                            </div>
                        </div>

                        <div>
                            <label className="block text-sm font-medium text-gray-700">Email address</label>
                            <input
                                name="email"
                                type="email"
                                autoComplete="email"
                                required
                                value={formData.email}
                                onChange={handleChange}
                                className="input-field mt-1"
                            />
                        </div>

                        <div>
                            <label className="block text-sm font-medium text-gray-700">Date of Birth</label>
                            <input
                                name="dob"
                                type="date"
                                required
                                value={formData.dob}
                                onChange={handleChange}
                                className="input-field mt-1"
                            />
                        </div>

                        <div>
                            <label className="block text-sm font-medium text-gray-700">Password</label>
                            <input
                                name="password"
                                type="password"
                                required
                                value={formData.password}
                                onChange={handleChange}
                                className="input-field mt-1"
                            />
                        </div>

                        <button
                            type="submit"
                            disabled={isLoading}
                            className="btn-primary w-full flex justify-center items-center gap-2 mt-4"
                        >
                            {isLoading ? 'Creating Account...' : (
                                <>
                                    <UserPlus className="w-4 h-4" /> Sign Up
                                </>
                            )}
                        </button>

                        <div className="relative mt-6">
                            <div className="absolute inset-0 flex items-center">
                                <div className="w-full border-t border-gray-200" />
                            </div>
                            <div className="relative flex justify-center text-sm">
                                <span className="bg-white px-2 text-gray-500">Or continue with</span>
                            </div>
                        </div>

                        <div className="flex justify-center mt-6">
                            <GoogleLogin
                                onSuccess={async (credentialResponse) => {
                                    try {
                                        setIsLoading(true);
                                        const res = await api.post('/auth/google', {
                                            token: credentialResponse.credential
                                        });
                                        localStorage.setItem('token', res.data.access_token);
                                        window.location.href = '/dashboard';
                                    } catch (err) {
                                        console.error("Google Signup Failed", err);
                                        const msg = err.response?.data?.detail || err.message || "Google Signup failed. Backend error.";
                                        setError(msg);
                                        setIsLoading(false);
                                    }
                                }}
                                onError={() => {
                                    console.log('Signup Failed');
                                    setError("Google Popup failed.");
                                }}
                                text="signup_with"
                            />
                        </div>
                    </form>

                    <div className="mt-6">
                        <div className="relative">
                            <div className="absolute inset-0 flex items-center">
                                <div className="w-full border-t border-gray-200" />
                            </div>
                            <div className="relative flex justify-center text-sm">
                                <span className="bg-white px-2 text-gray-500">
                                    Already have an account?
                                </span>
                            </div>
                        </div>
                        <div className="mt-6 grid grid-cols-1">
                            <Link
                                to="/login"
                                className="flex w-full justify-center rounded-lg border border-gray-300 bg-white py-2 px-4 text-sm font-medium text-gray-500 shadow-sm hover:bg-gray-50"
                            >
                                Sign in
                            </Link>
                        </div>
                    </div>
                </div>
            </div>
        </div>
    );
};

export default Register;
