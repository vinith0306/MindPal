import React, { useState, useRef, useEffect } from 'react';
import { Send, User, Bot, Loader2 } from 'lucide-react';
import api from '../api/axios';

const Chat = () => {
    // Mock initial messages for now as we don't have a real Chat API yet
    const [messages, setMessages] = useState([]);
    const [input, setInput] = useState('');
    const [isTyping, setIsTyping] = useState(false);
    const messagesEndRef = useRef(null);

    const scrollToBottom = () => {
        messagesEndRef.current?.scrollIntoView({ behavior: "smooth" });
    };

    useEffect(() => {
        scrollToBottom();
    }, [messages, isTyping]);

    useEffect(() => {
        const fetchHistory = async () => {
            try {
                const response = await api.get('/chat/history');
                // Transform backend format to UI format if needed
                // Backend: { sender: "user"|"ai", message_text: "..." }
                // Frontend expecting: { id: ..., sender: "user"|"bot", text: "..." }
                const formatted = response.data.map((msg, idx) => ({
                    id: msg.message_id || idx,
                    sender: msg.sender === 'ai' ? 'bot' : 'user',
                    text: msg.message_text
                }));
                // Reverse if backend returns newest first, but backend chat.py says: order_by(models.ChatMessage.timestamp.asc())
                // So it should be in correct order.
                setMessages(formatted);
            } catch (error) {
                console.error("Failed to load chat history", error);
            }
        };
        fetchHistory();
    }, []);

    const handleSend = async (e) => {
        e.preventDefault();
        if (!input.trim()) return;

        const userText = input;
        setInput(''); // Clear input immediately for better UX

        // Optimistic UI update
        const tempId = Date.now();
        const userMsg = { id: tempId, sender: 'user', text: userText };
        setMessages(prev => [...prev, userMsg]);
        setIsTyping(true);

        try {
            const response = await api.post('/chat/message', { message_text: userText });

            // Backend returns the created message object for the AI response?
            // Wait, look at chat.py: returns ai_msg (which is the AI's response)
            const aiMsg = {
                id: response.data.message_id,
                sender: 'bot',
                text: response.data.message_text
            };

            setMessages(prev => [...prev, aiMsg]);
        } catch (error) {
            console.error("Failed to send message", error);
            // Optionally add error handling UI here
            setMessages(prev => [...prev, { id: Date.now(), sender: 'bot', text: "Sorry, I'm having trouble connecting right now." }]);
        } finally {
            setIsTyping(false);
        }
    };

    return (
        <div className="h-[calc(100vh-8rem)] flex flex-col">
            <div className="mb-4">
                <h1 className="text-3xl font-bold text-gray-900">AI Companion</h1>
                <p className="text-gray-500 mt-1">A safe space to chat and vent.</p>
            </div>

            <div className="flex-1 bg-white rounded-2xl shadow-sm border border-gray-100 overflow-hidden flex flex-col">
                {/* Messages Area */}
                <div className="flex-1 overflow-y-auto p-6 space-y-6">
                    {messages.map((msg) => (
                        <div
                            key={msg.id}
                            className={`flex items-start gap-4 ${msg.sender === 'user' ? 'flex-row-reverse' : ''}`}
                        >
                            <div className={`w-10 h-10 rounded-full flex items-center justify-center flex-shrink-0 
                                ${msg.sender === 'user' ? 'bg-primary-100 text-primary-600' : 'bg-green-100 text-green-600'}`}>
                                {msg.sender === 'user' ? <User size={20} /> : <Bot size={20} />}
                            </div>

                            <div className={`max-w-[75%] p-4 rounded-2xl leading-relaxed
                                ${msg.sender === 'user'
                                    ? 'bg-primary-600 text-white rounded-tr-none'
                                    : 'bg-gray-100 text-gray-800 rounded-tl-none'}`}>
                                {msg.text}
                            </div>
                        </div>
                    ))}

                    {isTyping && (
                        <div className="flex items-start gap-4">
                            <div className="w-10 h-10 rounded-full bg-green-100 text-green-600 flex items-center justify-center flex-shrink-0">
                                <Bot size={20} />
                            </div>
                            <div className="bg-gray-100 p-4 rounded-2xl rounded-tl-none text-gray-500 italic flex items-center gap-2">
                                <Loader2 className="w-4 h-4 animate-spin" /> Typing...
                            </div>
                        </div>
                    )}
                    <div ref={messagesEndRef} />
                </div>

                {/* Input Area */}
                <div className="p-4 border-t border-gray-100 bg-gray-50">
                    <form onSubmit={handleSend} className="flex gap-4">
                        <input
                            type="text"
                            value={input}
                            onChange={(e) => setInput(e.target.value)}
                            placeholder="Type your message here..."
                            className="flex-1 input-field bg-white"
                        />
                        <button
                            type="submit"
                            disabled={!input.trim() || isTyping}
                            className={`p-3 rounded-xl bg-primary-600 text-white hover:bg-primary-500 transition-colors shadow-sm
                                ${(!input.trim() || isTyping) ? 'opacity-50 cursor-not-allowed' : ''}`}
                        >
                            <Send size={20} />
                        </button>
                    </form>
                </div>
            </div>
        </div>
    );
};

export default Chat;
