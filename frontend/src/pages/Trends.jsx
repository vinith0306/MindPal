import React, { useEffect, useState } from 'react';
import { LineChart, Line, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer, BarChart, Bar, Legend } from 'recharts';
import { Calendar, TrendingUp } from 'lucide-react';
import api from '../api/axios';

const Trends = () => {
    const [data, setData] = useState([]);
    const [loading, setLoading] = useState(true);

    useEffect(() => {
        const fetchData = async () => {
            try {
                // Fetch stats from backend
                const response = await api.get('/journals/');
                // Process data for charts
                const processedData = response.data.map(entry => ({
                    date: new Date(entry.datetime).toLocaleDateString(),
                    sentiment: entry.sentiment_score,
                    entry_id: entry.entry_id
                })).reverse(); // Show oldest to newest

                setData(processedData);
            } catch (error) {
                console.error("Error fetching trend data", error);
            } finally {
                setLoading(false);
            }
        };
        fetchData();
    }, []);

    if (loading) return <div className="p-8">Loading analytics...</div>;

    return (
        <div className="space-y-8">
            <div>
                <h1 className="text-3xl font-bold text-gray-900">Mood Trends</h1>
                <p className="text-gray-500 mt-2">Visualize your emotional journey over time.</p>
            </div>

            {/* Sentiment Over Time Chart */}
            <div className="bg-white p-6 rounded-2xl shadow-sm border border-gray-100">
                <div className="flex items-center justify-between mb-6">
                    <h2 className="text-xl font-bold text-gray-800 flex items-center gap-2">
                        <TrendingUp className="w-5 h-5 text-primary-500" />
                        Sentiment History
                    </h2>
                </div>

                <div className="h-80 w-full">
                    {data.length > 0 ? (
                        <ResponsiveContainer width="100%" height="100%">
                            <LineChart data={data}>
                                <CartesianGrid strokeDasharray="3 3" vertical={false} stroke="#E5E7EB" />
                                <XAxis dataKey="date" stroke="#9CA3AF" fontSize={12} tickLine={false} axisLine={false} />
                                <YAxis stroke="#9CA3AF" fontSize={12} tickLine={false} axisLine={false} domain={[-1, 1]} />
                                <Tooltip
                                    contentStyle={{ borderRadius: '12px', border: 'none', boxShadow: '0 4px 6px -1px rgb(0 0 0 / 0.1)' }}
                                />
                                <Line
                                    type="monotone"
                                    dataKey="sentiment"
                                    stroke="#0ea5e9"
                                    strokeWidth={3}
                                    dot={{ fill: '#0ea5e9', strokeWidth: 2, r: 4, stroke: '#fff' }}
                                    activeDot={{ r: 6 }}
                                />
                            </LineChart>
                        </ResponsiveContainer>
                    ) : (
                        <div className="h-full flex items-center justify-center text-gray-400">
                            No data available. Start journaling to see trends!
                        </div>
                    )}
                </div>
            </div>
        </div>
    );
};

export default Trends;
