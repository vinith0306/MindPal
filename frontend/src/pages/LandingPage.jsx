import React from 'react';
import { Link } from 'react-router-dom';
import { BookHeart, Lock, Sparkles, Brain } from 'lucide-react';

const LandingPage = () => {
    return (
        <div className="min-h-screen bg-gradient-to-b from-primary-50 to-white">
            {/* Navbar */}
            <nav className="p-6 flex justify-between items-center max-w-7xl mx-auto">
                <div className="flex items-center gap-2 text-primary-600 font-bold text-2xl">
                    <Brain className="w-8 h-8" />
                    <span>MindPal</span>
                </div>
                <div className="flex gap-4">
                    <Link to="/login" className="px-6 py-2 rounded-full text-primary-600 font-medium hover:bg-primary-50 transition-colors">
                        Login
                    </Link>
                    <Link to="/register" className="px-6 py-2 rounded-full bg-primary-600 text-white font-medium hover:bg-primary-500 shadow-md hover:shadow-lg transition-all">
                        Get Started
                    </Link>
                </div>
            </nav>

            {/* Hero Section */}
            <main className="max-w-7xl mx-auto px-6 py-20 flex flex-col items-center text-center">
                <div className="inline-flex items-center gap-2 px-4 py-2 rounded-full bg-calm-blue text-primary-900 font-medium text-sm mb-8 animate-fade-in-up">
                    <Sparkles className="w-4 h-4" />
                    <span>AI-Powered Mental Wellness</span>
                </div>

                <h1 className="text-5xl md:text-7xl font-bold text-gray-900 mb-6 leading-tight tracking-tight">
                    Your Safe Space for <br />
                    <span className="text-primary-600">Emotional Clarity</span>
                </h1>

                <p className="text-xl text-gray-600 mb-10 max-w-2xl leading-relaxed">
                    Track your mood, journal your thoughts, and receive personalized AI insights in a secure, private environment designed for your peace of mind.
                </p>

                <div className="flex flex-col sm:flex-row gap-4 w-full sm:w-auto">
                    <Link to="/register" className="px-8 py-4 rounded-xl bg-primary-600 text-white font-semibold text-lg hover:bg-primary-500 shadow-lg hover:shadow-xl transition-all transform hover:-translate-y-1">
                        Start Your Journey
                    </Link>
                    <Link to="/login" className="px-8 py-4 rounded-xl bg-white text-gray-700 font-semibold text-lg border border-gray-200 hover:border-primary-200 hover:bg-primary-50 transition-all">
                        I have an account
                    </Link>
                </div>

                {/* Feature Cards */}
                <div className="grid md:grid-cols-3 gap-8 mt-24 w-full">
                    <FeatureCard
                        icon={<BookHeart className="w-8 h-8 text-rose-500" />}
                        title="Smart Journaling"
                        description="Write freely and let our AI analyze your sentiments and emotions to help you understand yourself better."
                        color="bg-calm-rose"
                    />
                    <FeatureCard
                        icon={<Sparkles className="w-8 h-8 text-amber-500" />}
                        title="Personalized Insights"
                        description="Get tailored recommendations and mood trend analysis based on your daily entries."
                        color="bg-amber-50"
                    />
                    <FeatureCard
                        icon={<Lock className="w-8 h-8 text-emerald-500" />}
                        title="Private & Secure"
                        description="Your thoughts are yours alone. Bank-grade security ensures your data never leaves your specialized vault."
                        color="bg-calm-green"
                    />
                </div>
            </main>

            {/* Footer */}
            <footer className="mt-20 py-10 text-center text-gray-400 text-sm">
                <p>© 2025 MindPal AI. Prioritizing your mental health.</p>
            </footer>
        </div>
    );
};

const FeatureCard = ({ icon, title, description, color }) => (
    <div className="bg-white p-8 rounded-2xl shadow-sm border border-gray-100 hover:shadow-md transition-shadow flex flex-col items-start text-left">
        <div className={`p-3 rounded-xl ${color} mb-6`}>
            {icon}
        </div>
        <h3 className="text-xl font-bold text-gray-900 mb-3">{title}</h3>
        <p className="text-gray-600 leading-relaxed">{description}</p>
    </div>
);

export default LandingPage;
