import React, { useEffect, useState } from 'react';
import { Link } from 'react-router-dom';
import { PlusCircle, TrendingUp, Sparkles, BookOpen } from 'lucide-react';
import api from '../api/axios';
import { LineChart, Line, XAxis, YAxis, Tooltip, ResponsiveContainer, PieChart, Pie, Cell } from 'recharts';

const Dashboard = () => {
    const [stats, setStats] = useState(null);
    const [loading, setLoading] = useState(true);

    useEffect(() => {
        const fetchStats = async () => {
            try {
                const response = await api.get('/dashboard/stats');
                setStats(response.data);
            } catch (error) {
                console.error("Failed to fetch stats", error);
            } finally {
                setLoading(false);
            }
        };
        fetchStats();
    }, []);

    if (loading) return <div className="p-8">Loading dashboard...</div>;

    return (
        <div className="space-y-6">
            {/* Quick Stats Row */}
            <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
                <div className="bg-white p-6 rounded-2xl shadow-sm border border-gray-100">
                    <div className="flex justify-between items-start">
                        <div>
                            <p className="text-sm font-medium text-gray-500">Total Entries</p>
                            <h3 className="text-3xl font-bold text-gray-900 mt-2">{stats?.total_entries || 0}</h3>
                        </div>
                        <div className="p-3 bg-blue-50 rounded-xl text-primary-600">
                            <BookOpen size={24} />
                        </div>
                    </div>
                </div>

                <div className="bg-white p-6 rounded-2xl shadow-sm border border-gray-100">
                    <div className="flex justify-between items-start">
                        <div>
                            <p className="text-sm font-medium text-gray-500">Avg. Sentiment</p>
                            <h3 className="text-3xl font-bold text-gray-900 mt-2">{stats?.average_sentiment || 0}</h3>
                        </div>
                        <div className="p-3 bg-green-50 rounded-xl text-green-600">
                            <TrendingUp size={24} />
                        </div>
                    </div>
                </div>

                <div className="bg-white p-6 rounded-2xl shadow-sm border border-gray-100">
                    <Link to="/journal" className="flex flex-col items-center justify-center h-full text-center hover:bg-primary-50 transition-colors rounded-xl p-2 group">
                        <div className="p-4 bg-primary-100 rounded-full text-primary-600 mb-2 group-hover:bg-white group-hover:scale-110 transition-transform">
                            <PlusCircle size={32} />
                        </div>
                        <span className="font-semibold text-primary-900">New Journal Entry</span>
                    </Link>
                </div>
            </div>

            <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
                {/* Recent Activity */}
                <div className="bg-white p-6 rounded-2xl shadow-sm border border-gray-100">
                    <h2 className="text-lg font-bold text-gray-900 mb-6 flex items-center gap-2">
                        <BookOpen className="w-5 h-5 text-gray-400" />
                        Recent Entries
                    </h2>
                    <div className="space-y-4">
                        {stats?.recent_activity?.length > 0 ? (
                            stats.recent_activity.map((entry) => (
                                <div key={entry.entry_id} className="p-4 rounded-xl bg-gray-50 hover:bg-gray-100 transition-colors">
                                    <div className="flex justify-between items-center mb-2">
                                        <span className="text-xs font-semibold text-gray-500">
                                            {new Date(entry.datetime).toLocaleDateString()}
                                        </span>
                                        {/* Sentiment Badge - Simplified without emotion name if not available yet */}
                                        <span className={`px-2 py-1 rounded-full text-xs font-medium ${entry.sentiment_score > 0 ? 'bg-green-100 text-green-700' : 'bg-blue-100 text-blue-700'}`}>
                                            {entry.sentiment_score > 0 ? 'Positive' : 'Neutral/Negative'}
                                        </span>
                                    </div>
                                    <p className="text-gray-700 line-clamp-2 text-sm">{entry.journal_text}</p>
                                </div>
                            ))
                        ) : (
                            <div className="text-center py-8 text-gray-400 italic">No entries yet. Start writing!</div>
                        )}
                    </div>
                </div>

                {/* Mood Distribution (Placeholder for now, using dummy data if empty) */}
                <div className="bg-white p-6 rounded-2xl shadow-sm border border-gray-100">
                    <h2 className="text-lg font-bold text-gray-900 mb-6 flex items-center gap-2">
                        <Sparkles className="w-5 h-5 text-amber-400" />
                        Mood Overview
                    </h2>
                    <div className="h-64 flex items-center justify-center">
                        {stats?.mood_distribution && Object.keys(stats.mood_distribution).length > 0 ? (
                            <ResponsiveContainer width="100%" height="100%">
                                <PieChart>
                                    <Pie
                                        data={Object.entries(stats.mood_distribution).map(([name, value]) => ({ name, value }))}
                                        cx="50%"
                                        cy="50%"
                                        innerRadius={60}
                                        outerRadius={80}
                                        paddingAngle={5}
                                        dataKey="value"
                                    >
                                        {Object.keys(stats.mood_distribution).map((entry, index) => (
                                            <Cell key={`cell-${index}`} fill={['#60A5FA', '#34D399', '#F87171', '#FBBF24', '#A78BFA'][index % 5]} />
                                        ))}
                                    </Pie>
                                    <Tooltip />
                                </PieChart>
                            </ResponsiveContainer>
                        ) : (
                            <p className="text-gray-400">Write more entries to see your mood distribution!</p>
                        )}
                    </div>
                </div>
            </div>
        </div>
    );
};

export default Dashboard;
