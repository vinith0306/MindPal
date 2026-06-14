import React from 'react';

export const TrendsPlaceholder = () => (
    <div className="p-8 text-center bg-white rounded-2xl shadow-sm border border-gray-100 h-96 flex flex-col items-center justify-center">
        <h2 className="text-2xl font-bold text-gray-800 mb-2">Mood Trends Coming Soon</h2>
        <p className="text-gray-500">Visualize your emotional journey over time.</p>
    </div>
);

export const RecommendationsPlaceholder = () => (
    <div className="p-8 text-center bg-white rounded-2xl shadow-sm border border-gray-100 h-96 flex flex-col items-center justify-center">
        <h2 className="text-2xl font-bold text-gray-800 mb-2">Personalized Recommendations</h2>
        <p className="text-gray-500">Get tailored advice based on your current mood.</p>
    </div>
);

export const ChatPlaceholder = () => (
    <div className="p-8 text-center bg-white rounded-2xl shadow-sm border border-gray-100 h-96 flex flex-col items-center justify-center">
        <h2 className="text-2xl font-bold text-gray-800 mb-2">AI Companion</h2>
        <p className="text-gray-500">Chat with our supportive AI assistant.</p>
    </div>
);
