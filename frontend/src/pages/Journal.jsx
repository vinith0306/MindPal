import React, { useState } from 'react';
import { useNavigate } from 'react-router-dom';
import { Save, Loader2, Sparkles, AlertTriangle } from 'lucide-react';
import axios from 'axios';
import api from '../api/axios';

const Journal = () => {
    const [text, setText] = useState('');
    const [loading, setLoading] = useState(false);
    const [analyzing, setAnalyzing] = useState(false);
    const [result, setResult] = useState(null); // To store AI result immediately after submission
    const navigate = useNavigate();

    const handleSubmit = async (e) => {
        e.preventDefault();
        // 1. VISIBLE PROOF: Button Clicked
        alert("Sending to AI... Please wait.");

        if (!text.trim()) {
            alert("Text is empty! Write something first.");
            return;
        }

        setLoading(true);
        setAnalyzing(true);

        try {
            const response = await api.post('/journals/', { journal_text: text });
            // 2. VISIBLE PROOF: Backend Replied
            alert("AI Finished! Loading results...");
            console.log("Journal Saved", response.data);
            setResult(response.data);
        } catch (error) {
            // 3. VISIBLE PROOF: Error
            console.error("Failed to save journal", error);

            let debugInfo = "";
            if (error.response) {
                // The request was made and the server responded with a status code
                // that falls out of the range of 2xx
                debugInfo = `Status: ${error.response.status}\nData: ${JSON.stringify(error.response.data)}`;
            } else if (error.request) {
                // The request was made but no response was received
                debugInfo = "No response received from server (The request was sent but timed out or got blocked).";
            } else {
                // Something happened in setting up the request that triggered an Error
                debugInfo = `Request Setup Error: ${error.message}`;
            }

            alert(`AI Error: ${error.message}\n${debugInfo}\nTarget: ${api.defaults.baseURL}/journals/`);
        } finally {
            setLoading(false);
            setAnalyzing(false);
        }
    };

    if (result) {
        return (
            <div className="max-w-2xl mx-auto space-y-6">
                <div className="bg-white p-8 rounded-2xl shadow-lg border border-primary-100 text-center">
                    <div className="w-16 h-16 bg-primary-100 rounded-full flex items-center justify-center mx-auto mb-4">
                        <Sparkles className="w-8 h-8 text-primary-600" />
                    </div>
                    <h2 className="text-2xl font-bold text-gray-900 mb-2">Entry Analyzed!</h2>
                    <p className="text-gray-500 mb-6">Here is what we gathered from your thoughts.</p>

                    <div className="grid grid-cols-2 gap-4 mb-8">
                        <div className="p-4 bg-gray-50 rounded-xl">
                            <p className="text-sm text-gray-500">Sentiment Score</p>
                            <p className="text-xl font-bold text-primary-600">{result.sentiment_score?.toFixed(2) || '0.00'}</p>
                        </div>
                        <div className="p-4 bg-gray-50 rounded-xl">
                            <p className="text-sm text-gray-500">Detected Emotion</p>
                            <p className="text-xl font-bold text-primary-600 capitalize">
                                {result.emotion_label || (result.sentiment_score > 0.1 ? 'Positive' : 'Neutral')}
                            </p>
                        </div>
                    </div>

                    {result.keywords && (
                        <div className="mb-8">
                            <p className="text-sm text-gray-500 mb-2">Key Topics</p>
                            <div className="flex flex-wrap justify-center gap-2">
                                {result.keywords.split(',').map((tag, i) => (
                                    <span key={i} className="px-3 py-1 bg-primary-50 text-primary-700 rounded-full text-sm font-medium">
                                        {tag.trim()}
                                    </span>
                                ))}
                            </div>
                        </div>
                    )}

                    {result.ai_recommendation && (
                        <div className="text-left bg-blue-50 p-6 rounded-xl mb-8">
                            <h3 className="font-semibold text-blue-900 mb-3 flex items-center gap-2">
                                <Sparkles size={18} /> Recommended for you
                            </h3>
                            <ul className="space-y-2">
                                {/* Handle both string (piped) and potential list formats */}
                                {(typeof result.ai_recommendation === 'string'
                                    ? result.ai_recommendation.split('|')
                                    : result.ai_recommendation
                                ).map((rec, idx) => (
                                    <li key={idx} className="flex items-start gap-2 text-blue-800 text-sm">
                                        <div className="w-1.5 h-1.5 bg-blue-400 rounded-full mt-1.5 flex-shrink-0"></div>
                                        {rec}
                                    </li>
                                ))}
                            </ul>
                        </div>
                    )}

                    <button
                        onClick={() => navigate('/dashboard')}
                        className="bg-primary-600 text-white px-8 py-3 rounded-xl font-semibold hover:bg-primary-700 transition w-full"
                    >
                        Go to Dashboard
                    </button>
                    <button
                        onClick={() => { setResult(null); setText(''); }}
                        className="mt-4 text-gray-500 hover:text-gray-700 text-sm font-medium"
                    >
                        Write Another Entry
                    </button>
                </div>
            </div>
        );
    }

    return (
        <div className="max-w-4xl mx-auto">
            <div className="mb-8">
                <h1 className="text-3xl font-bold text-gray-900">New Journal Entry</h1>
                <p className="text-gray-500 mt-2">Speak your mind freely. Our AI is here to listen and understand.</p>
            </div>

            <div className="bg-white rounded-2xl shadow-sm border border-gray-100 overflow-hidden">
                <form onSubmit={handleSubmit} className="p-6">
                    <textarea
                        value={text}
                        onChange={(e) => setText(e.target.value)}
                        placeholder="How are you feeling right now? What's on your mind?"
                        className="w-full h-64 p-4 text-lg text-gray-700 placeholder-gray-300 bg-gray-50 rounded-xl border-none focus:ring-2 focus:ring-primary-100 resize-none transition-all"
                        disabled={loading}
                    ></textarea>

                    <div className="mt-6 flex justify-between items-center">
                        <div className="text-sm text-gray-400">
                            {text.length} characters
                        </div>
                        <div className="flex gap-2">
                            <button
                                type="button"
                                onClick={async () => {
                                    alert("Testing connection to http://127.0.0.1:8000/ ...");
                                    try {
                                        // Bypass the /api/v1 baseURL to hit the real root
                                        await axios.get('http://127.0.0.1:8000/');
                                        alert("Backend is CONNECTED! ✅");
                                    } catch (e) {
                                        console.error(e);
                                        alert(`Backend is DEAD ❌\nERROR: ${e.message}`);
                                    }
                                }}
                                className="px-4 py-3 rounded-xl font-semibold text-gray-500 bg-gray-100 hover:bg-gray-200 transition-all"
                            >
                                Test Connection
                            </button>
                            <button
                                type="submit"
                                disabled={loading || !text.trim()}
                                className={`flex items-center gap-2 px-8 py-3 rounded-xl font-semibold text-white transition-all
                            ${loading || !text.trim() ? 'bg-gray-300 cursor-not-allowed' : 'bg-primary-600 hover:bg-primary-500 shadow-lg hover:shadow-xl'}`}
                            >
                                {loading ? (
                                    <>
                                        <Loader2 className="w-5 h-5 animate-spin" />
                                        {analyzing ? 'AI Analyzing...' : 'Saving...'}
                                    </>
                                ) : (
                                    <>
                                        <Sparkles className="w-5 h-5" />
                                        Analyze & Save
                                    </>
                                )}
                            </button>
                        </div>
                    </div>
                </form>
            </div>

            {/* Safety Notice */}
            <div className="mt-8 p-4 bg-amber-50 rounded-xl border border-amber-100 flex gap-3 text-amber-800 text-sm">
                <AlertTriangle className="w-5 h-5 flex-shrink-0" />
                <p>
                    Your entries are private and analyzed by AI to provide insights.
                    If you are in immediate danger or need urgent help, please contact emergency services.
                </p>
            </div>
        </div>
    );
};

export default Journal;
