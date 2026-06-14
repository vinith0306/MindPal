import React, { useEffect, useState } from 'react';
import { Lightbulb, Coffee, Wind, BookOpen, Music, Sparkles, Calendar, Loader2 } from 'lucide-react';
import api from '../api/axios';

const Recommendations = () => {
    const [personalizedRecs, setPersonalizedRecs] = useState([]);
    const [loading, setLoading] = useState(true);

    useEffect(() => {
        const fetchRecommendations = async () => {
            try {
                const response = await api.get('/journals/');
                
                // Filter journals that have recommendations and extract them
                const recs = response.data
                    .filter(entry => entry.ai_recommendation)
                    .map(entry => {
                        // Split the recommendations string by pipe (|)
                        const rawList = entry.ai_recommendation.split('|').map(r => r.trim()).filter(Boolean);
                        
                        let analysis = '';
                        const tips = [];
                        
                        rawList.forEach(item => {
                            if (item.startsWith('🧠 Analysis:')) {
                                analysis = item.replace('🧠 Analysis:', '').trim();
                            } else {
                                tips.push(item);
                            }
                        });

                        return {
                            id: entry.entry_id,
                            date: new Date(entry.datetime).toLocaleDateString(undefined, {
                                month: 'short',
                                day: 'numeric',
                                year: 'numeric'
                            }),
                            emotion: entry.emotion_label || 'Reflection',
                            analysis,
                            tips
                        };
                    });

                setPersonalizedRecs(recs);
            } catch (error) {
                console.error("Failed to load recommendations", error);
            } finally {
                setLoading(false);
            }
        };

        fetchRecommendations();
    }, []);

    // Curated general recommendations
    const curatedRecommendations = [
        {
            id: 1,
            category: 'Anxiety',
            title: '4-7-8 Breathing Technique',
            description: 'Inhale for 4 seconds, hold for 7 seconds, and exhale completely for 8 seconds. Repeating this 4 times will naturally soothe your nervous system.',
            icon: <Wind className="w-6 h-6 text-blue-500" />,
            color: 'bg-blue-50 border-blue-100 text-blue-900'
        },
        {
            id: 2,
            category: 'Low Mood',
            title: 'Mindful Outdoor Walk',
            description: 'Step outside for a 10-minute walk. Challenge yourself to notice 5 visual elements, 4 textures/feels, 3 sounds, and 2 smells in your environment.',
            icon: <Coffee className="w-6 h-6 text-amber-500" />,
            color: 'bg-amber-50 border-amber-100 text-amber-900'
        },
        {
            id: 3,
            category: 'Stress',
            title: 'Auditory Calm',
            description: 'Close your eyes and listen to ambient soundscapes or Lo-Fi frequencies (like 528Hz Solfeggio) to reduce stress levels and quiet the mind.',
            icon: <Music className="w-6 h-6 text-purple-500" />,
            color: 'bg-purple-50 border-purple-100 text-purple-900'
        },
        {
            id: 4,
            category: 'Reflection',
            title: 'Gratitude Reflection',
            description: 'Take 2 minutes to think about three small things you are grateful for today. Acknowledging small comforts improves daily outlook and resilience.',
            icon: <BookOpen className="w-6 h-6 text-green-500" />,
            color: 'bg-green-50 border-green-100 text-green-900'
        }
    ];

    if (loading) {
        return (
            <div className="min-h-[50vh] flex items-center justify-center flex-col gap-3">
                <Loader2 className="w-8 h-8 text-primary-500 animate-spin" />
                <span className="text-gray-500 font-medium">Curating your wellness path...</span>
            </div>
        );
    }

    return (
        <div className="space-y-10 pb-12">
            <div>
                <h1 className="text-3xl font-bold text-gray-900">Your Recommendations</h1>
                <p className="text-gray-500 mt-2">Coping strategies tailored to your feelings and general wellness exercises.</p>
            </div>

            {/* Dynamic AI recommendations section */}
            <div className="space-y-6">
                <h2 className="text-xl font-bold text-gray-800 flex items-center gap-2">
                    <Sparkles className="w-5 h-5 text-amber-500" />
                    Personalized Coping Strategies
                </h2>

                {personalizedRecs.length > 0 ? (
                    <div className="grid grid-cols-1 gap-6">
                        {personalizedRecs.slice(0, 3).map((entry) => (
                            <div key={entry.id} className="bg-white rounded-2xl shadow-sm border border-gray-100 p-6 space-y-4 hover:shadow-md transition-shadow">
                                <div className="flex justify-between items-start">
                                    <div className="flex items-center gap-2">
                                        <span className="px-3 py-1 rounded-full text-xs font-semibold uppercase tracking-wider bg-primary-50 text-primary-700">
                                            {entry.emotion}
                                        </span>
                                        <span className="text-xs text-gray-400 flex items-center gap-1">
                                            <Calendar className="w-3.5 h-3.5" />
                                            {entry.date}
                                        </span>
                                    </div>
                                </div>

                                {entry.analysis && (
                                    <p className="text-sm text-gray-600 bg-gray-50 p-4 rounded-xl border border-gray-100 italic">
                                        "{entry.analysis}"
                                    </p>
                                )}

                                <div className="space-y-3">
                                    <p className="text-xs font-bold text-gray-400 uppercase tracking-wider">AI Recommended Practices</p>
                                    <ul className="grid grid-cols-1 md:grid-cols-3 gap-4">
                                        {entry.tips.map((tip, idx) => (
                                            <li key={idx} className="bg-gradient-to-br from-primary-50 to-white border border-primary-100 p-4 rounded-xl text-sm text-primary-900 leading-relaxed relative overflow-hidden flex flex-col justify-between">
                                                <div className="flex gap-2">
                                                    <span className="font-bold text-primary-300 text-lg leading-none">0{idx + 1}</span>
                                                    <span>{tip}</span>
                                                </div>
                                            </li>
                                        ))}
                                    </ul>
                                </div>
                            </div>
                        ))}
                    </div>
                ) : (
                    <div className="bg-white rounded-2xl border border-dashed border-gray-200 p-8 text-center text-gray-500">
                        <Sparkles className="w-8 h-8 text-gray-300 mx-auto mb-2" />
                        <p className="font-medium">No personalized recommendations yet.</p>
                        <p className="text-sm text-gray-400 mt-1">Start writing journal entries in the Journal page, and our AI will suggest coping mechanisms based on your mood.</p>
                    </div>
                )}
            </div>

            {/* General Curated Recommendations */}
            <div className="space-y-6">
                <h2 className="text-xl font-bold text-gray-800 flex items-center gap-2">
                    <Lightbulb className="w-5 h-5 text-primary-500" />
                    General Wellness Activities
                </h2>

                <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
                    {curatedRecommendations.map((rec) => (
                        <div key={rec.id} className="bg-white p-6 rounded-2xl shadow-sm border border-gray-100 hover:shadow-md transition-all">
                            <div className="flex items-start gap-4">
                                <div className={`p-4 rounded-xl ${rec.color.split(' ')[0]} flex-shrink-0`}>
                                    {rec.icon}
                                </div>
                                <div>
                                    <h3 className="text-lg font-bold text-gray-900 mb-1">{rec.title}</h3>
                                    <div className="text-xs font-semibold text-gray-400 uppercase tracking-wide mb-2">{rec.category}</div>
                                    <p className="text-gray-600 leading-relaxed text-sm">
                                        {rec.description}
                                    </p>
                                </div>
                            </div>
                        </div>
                    ))}
                </div>
            </div>
        </div>
    );
};

export default Recommendations;
