import React, { useState, useEffect, useRef } from 'react';
import api from '../api/axios';
import {
    Activity,
    Database,
    Cloud,
    Cpu,
    HardDrive,
    Terminal,
    RefreshCw,
    Play,
    Pause,
    Search,
    Server,
    ShieldAlert,
    ShieldCheck
} from 'lucide-react';

const Monitoring = () => {
    const [health, setHealth] = useState(null);
    const [metrics, setMetrics] = useState(null);
    const [logs, setLogs] = useState([]);
    const [filterLevel, setFilterLevel] = useState('');
    const [searchQuery, setSearchQuery] = useState('');
    const [autoRefresh, setAutoRefresh] = useState(true);
    const [loading, setLoading] = useState(true);
    const [error, setError] = useState(null);
    const logEndRef = useRef(null);

    const fetchData = async () => {
        try {
            const [healthRes, metricsRes, logsRes] = await Promise.all([
                api.get('/monitoring/health'),
                api.get('/monitoring/metrics'),
                api.get('/monitoring/logs?lines=150')
            ]);

            setHealth(healthRes.data);
            setMetrics(metricsRes.data);
            setLogs(logsRes.data.logs || []);
            setError(null);
        } catch (err) {
            console.error('Error fetching monitoring data:', err);
            setError('Failed to connect to the monitoring services. The backend might be offline or building.');
        } finally {
            setLoading(false);
        }
    };

    // Auto-refresh timer
    useEffect(() => {
        fetchData();
        
        let intervalId;
        if (autoRefresh) {
            intervalId = setInterval(() => {
                fetchData();
            }, 3000); // Poll every 3 seconds
        }

        return () => {
            if (intervalId) clearInterval(intervalId);
        };
    }, [autoRefresh]);

    // Auto-scroll logs
    useEffect(() => {
        if (logEndRef.current) {
            logEndRef.current.scrollIntoView({ behavior: 'smooth' });
        }
    }, [logs]);

    const formatUptime = (seconds) => {
        if (!seconds) return '0s';
        const h = Math.floor(seconds / 3600);
        const m = Math.floor((seconds % 3600) / 60);
        const s = Math.floor(seconds % 60);
        return `${h}h ${m}m ${s}s`;
    };

    const getLogColor = (line) => {
        if (line.includes('- ERROR -')) return 'text-red-400 font-bold';
        if (line.includes('- WARNING -')) return 'text-yellow-400 font-medium';
        if (line.includes('- INFO -')) return 'text-green-300';
        return 'text-gray-300';
    };

    const filteredLogs = logs.filter(log => {
        const matchesLevel = filterLevel === '' || log.includes(`- ${filterLevel} -`);
        const matchesSearch = searchQuery === '' || log.toLowerCase().includes(searchQuery.toLowerCase());
        return matchesLevel && matchesSearch;
    });

    if (loading && !health) {
        return (
            <div className="flex flex-col items-center justify-center min-h-[60vh] gap-4">
                <RefreshCw className="w-8 h-8 text-primary-500 animate-spin" />
                <p className="text-gray-500 font-medium">Fetching system health telemetry...</p>
            </div>
        );
    }

    return (
        <div className="space-y-6 max-w-7xl mx-auto p-4 md:p-6">
            {/* Header */}
            <div className="flex flex-col md:flex-row md:items-center justify-between gap-4 bg-white p-6 rounded-2xl border border-gray-100 shadow-sm">
                <div>
                    <h1 className="text-2xl font-bold text-gray-900 flex items-center gap-2">
                        <Activity className="text-primary-600 w-7 h-7 animate-pulse" />
                        System Status & Cloud Telemetry
                    </h1>
                    <p className="text-gray-500 text-sm mt-1">
                        Real-time status metrics of SQL/NoSQL databases, AWS S3 storage, and application request logs.
                    </p>
                </div>
                <div className="flex items-center gap-3">
                    <button
                        onClick={() => setAutoRefresh(!autoRefresh)}
                        className={`flex items-center gap-2 px-4 py-2 rounded-xl text-sm font-medium transition-all ${
                            autoRefresh 
                                ? 'bg-primary-50 text-primary-700 border border-primary-100' 
                                : 'bg-gray-100 text-gray-600 border border-gray-200'
                        }`}
                    >
                        {autoRefresh ? <Pause size={16} /> : <Play size={16} />}
                        {autoRefresh ? 'Auto Refreshing' : 'Paused'}
                    </button>
                    <button
                        onClick={fetchData}
                        className="p-2 text-gray-500 hover:text-primary-600 bg-white border border-gray-200 hover:border-primary-100 rounded-xl transition-colors shadow-sm"
                        title="Refresh Now"
                    >
                        <RefreshCw size={18} />
                    </button>
                </div>
            </div>

            {error && (
                <div className="bg-red-50 border border-red-200 text-red-700 p-4 rounded-xl flex items-start gap-3 text-sm">
                    <ShieldAlert className="w-5 h-5 shrink-0 mt-0.5" />
                    <div>
                        <span className="font-semibold">Connection Alert:</span> {error}
                    </div>
                </div>
            )}

            {/* Health Grid */}
            <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-4">
                {/* MySQL */}
                <div className="bg-white p-6 rounded-2xl border border-gray-100 shadow-sm flex flex-col justify-between">
                    <div className="flex items-center justify-between">
                        <div className="p-3 bg-blue-50 text-blue-600 rounded-xl">
                            <Database size={24} />
                        </div>
                        {health?.services?.mysql?.status === 'healthy' ? (
                            <span className="flex items-center gap-1 text-xs font-semibold px-2.5 py-1 bg-green-50 text-green-700 rounded-full">
                                <ShieldCheck size={14} /> Connected
                            </span>
                        ) : (
                            <span className="flex items-center gap-1 text-xs font-semibold px-2.5 py-1 bg-red-50 text-red-700 rounded-full">
                                <ShieldAlert size={14} /> Offline
                            </span>
                        )}
                    </div>
                    <div className="mt-4">
                        <h3 className="text-gray-500 text-xs font-semibold uppercase tracking-wider">MySQL RDBMS</h3>
                        <p className="text-lg font-bold text-gray-900 mt-1">mental_health_db</p>
                        <p className="text-xs text-gray-400 mt-1">Containerized Service (Port 3306)</p>
                    </div>
                </div>

                {/* MongoDB */}
                <div className="bg-white p-6 rounded-2xl border border-gray-100 shadow-sm flex flex-col justify-between">
                    <div className="flex items-center justify-between">
                        <div className="p-3 bg-emerald-50 text-emerald-600 rounded-xl">
                            <Database size={24} />
                        </div>
                        {health?.services?.mongodb?.status === 'healthy' ? (
                            <span className="flex items-center gap-1 text-xs font-semibold px-2.5 py-1 bg-green-50 text-green-700 rounded-full">
                                <ShieldCheck size={14} /> Connected
                            </span>
                        ) : (
                            <span className="flex items-center gap-1 text-xs font-semibold px-2.5 py-1 bg-red-50 text-red-700 rounded-full">
                                <ShieldAlert size={14} /> Offline
                            </span>
                        )}
                    </div>
                    <div className="mt-4">
                        <h3 className="text-gray-500 text-xs font-semibold uppercase tracking-wider">MongoDB Document Store</h3>
                        <p className="text-lg font-bold text-gray-900 mt-1">mental_health_nosql</p>
                        <p className="text-xs text-gray-400 mt-1">Containerized Service (Port 27017)</p>
                    </div>
                </div>

                {/* AWS S3 */}
                <div className="bg-white p-6 rounded-2xl border border-gray-100 shadow-sm flex flex-col justify-between">
                    <div className="flex items-center justify-between">
                        <div className="p-3 bg-orange-50 text-orange-600 rounded-xl">
                            <Cloud size={24} />
                        </div>
                        {health?.services?.aws_s3?.status === 'healthy' ? (
                            <span className="flex items-center gap-1 text-xs font-semibold px-2.5 py-1 bg-green-50 text-green-700 rounded-full">
                                <ShieldCheck size={14} /> Healthy
                            </span>
                        ) : health?.services?.aws_s3?.status === 'unconfigured' ? (
                            <span className="flex items-center gap-1 text-xs font-semibold px-2.5 py-1 bg-yellow-50 text-yellow-700 rounded-full">
                                Unconfigured
                            </span>
                        ) : (
                            <span className="flex items-center gap-1 text-xs font-semibold px-2.5 py-1 bg-red-50 text-red-700 rounded-full">
                                <ShieldAlert size={14} /> Error
                            </span>
                        )}
                    </div>
                    <div className="mt-4">
                        <h3 className="text-gray-500 text-xs font-semibold uppercase tracking-wider">AWS S3 Cloud Backups</h3>
                        <p className="text-base font-bold text-gray-900 mt-1 truncate">
                            {health?.services?.aws_s3?.bucket || 'Not configured'}
                        </p>
                        <p className="text-xs text-gray-400 mt-1">Real-time DB Synchronization</p>
                    </div>
                </div>

                {/* CloudWatch */}
                <div className="bg-white p-6 rounded-2xl border border-gray-100 shadow-sm flex flex-col justify-between">
                    <div className="flex items-center justify-between">
                        <div className="p-3 bg-purple-50 text-purple-600 rounded-xl">
                            <Cloud size={24} />
                        </div>
                        {health?.services?.aws_cloudwatch?.status === 'healthy' ? (
                            <span className="flex items-center gap-1 text-xs font-semibold px-2.5 py-1 bg-green-50 text-green-700 rounded-full">
                                <ShieldCheck size={14} /> Syncing
                            </span>
                        ) : health?.services?.aws_cloudwatch?.status === 'unconfigured' ? (
                            <span className="flex items-center gap-1 text-xs font-semibold px-2.5 py-1 bg-yellow-50 text-yellow-700 rounded-full">
                                Unconfigured
                            </span>
                        ) : (
                            <span className="flex items-center gap-1 text-xs font-semibold px-2.5 py-1 bg-red-50 text-red-700 rounded-full">
                                <ShieldAlert size={14} /> Error
                            </span>
                        )}
                    </div>
                    <div className="mt-4">
                        <h3 className="text-gray-500 text-xs font-semibold uppercase tracking-wider">AWS CloudWatch Logs</h3>
                        <p className="text-lg font-bold text-gray-900 mt-1">
                            {health?.services?.aws_cloudwatch?.status === 'healthy' ? 'Active Logs' : 'Disabled'}
                        </p>
                        <p className="text-xs text-gray-400 mt-1">Async Cloud Event Forwarding</p>
                    </div>
                </div>
            </div>

            {/* Metrics & Uptime */}
            <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
                {/* Hardware Telemetry */}
                <div className="bg-white p-6 rounded-2xl border border-gray-100 shadow-sm lg:col-span-2 space-y-6">
                    <h2 className="text-lg font-bold text-gray-900 flex items-center gap-2">
                        <Server className="w-5 h-5 text-gray-500" />
                        Host Hardware Telemetry
                    </h2>

                    {metrics?.system ? (
                        <div className="space-y-5">
                            {/* CPU */}
                            <div>
                                <div className="flex justify-between text-sm font-semibold text-gray-700 mb-1">
                                    <span className="flex items-center gap-1.5"><Cpu size={16} /> CPU Core Load</span>
                                    <span>{metrics.system.cpu_percent}%</span>
                                </div>
                                <div className="w-full bg-gray-100 rounded-full h-3">
                                    <div
                                        className={`h-3 rounded-full transition-all duration-500 ${
                                            metrics.system.cpu_percent > 80 ? 'bg-red-500' : metrics.system.cpu_percent > 50 ? 'bg-yellow-500' : 'bg-primary-600'
                                        }`}
                                        style={{ width: `${metrics.system.cpu_percent}%` }}
                                    ></div>
                                </div>
                            </div>

                            {/* Memory */}
                            <div>
                                <div className="flex justify-between text-sm font-semibold text-gray-700 mb-1">
                                    <span className="flex items-center gap-1.5"><HardDrive size={16} /> Memory (RAM) Usage</span>
                                    <span>{metrics.system.memory_percent}% ({metrics.system.memory_used_gb} GB / {metrics.system.memory_total_gb} GB)</span>
                                </div>
                                <div className="w-full bg-gray-100 rounded-full h-3">
                                    <div
                                        className={`h-3 rounded-full transition-all duration-500 ${
                                            metrics.system.memory_percent > 85 ? 'bg-red-500' : metrics.system.memory_percent > 65 ? 'bg-yellow-500' : 'bg-primary-600'
                                        }`}
                                        style={{ width: `${metrics.system.memory_percent}%` }}
                                    ></div>
                                </div>
                            </div>

                            {/* Disk */}
                            <div>
                                <div className="flex justify-between text-sm font-semibold text-gray-700 mb-1">
                                    <span className="flex items-center gap-1.5"><HardDrive size={16} /> Root Disk Space</span>
                                    <span>{metrics.system.disk_percent}% ({metrics.system.disk_used_gb} GB / {metrics.system.disk_total_gb} GB)</span>
                                </div>
                                <div className="w-full bg-gray-100 rounded-full h-3">
                                    <div
                                        className="bg-primary-600 h-3 rounded-full transition-all duration-500"
                                        style={{ width: `${metrics.system.disk_percent}%` }}
                                    ></div>
                                </div>
                            </div>
                        </div>
                    ) : (
                        <p className="text-gray-500 text-sm italic">Telemetry metrics currently unavailable.</p>
                    )}
                </div>

                {/* Process Stats */}
                <div className="bg-white p-6 rounded-2xl border border-gray-100 shadow-sm space-y-4">
                    <h2 className="text-lg font-bold text-gray-900 flex items-center gap-2">
                        <Cpu className="w-5 h-5 text-gray-500" />
                        Application Container
                    </h2>
                    
                    {metrics?.process ? (
                        <div className="space-y-4 text-sm divide-y divide-gray-100">
                            <div className="flex justify-between py-2">
                                <span className="text-gray-500">FastAPI Process ID (PID)</span>
                                <span className="font-semibold text-gray-900">{metrics.process.pid}</span>
                            </div>
                            <div className="flex justify-between py-2">
                                <span className="text-gray-500">Uptime</span>
                                <span className="font-semibold text-primary-600">{formatUptime(metrics.process.uptime_seconds)}</span>
                            </div>
                            <div className="flex justify-between py-2">
                                <span className="text-gray-500">Python Memory footprint</span>
                                <span className="font-semibold text-gray-900">{metrics.process.memory_rss_mb} MB</span>
                            </div>
                            <div className="flex justify-between py-2">
                                <span className="text-gray-500">Container Platform</span>
                                <span className="font-semibold text-gray-900">{metrics.process.platform} ({metrics.process.platform_release})</span>
                            </div>
                        </div>
                    ) : (
                        <p className="text-gray-500 text-sm italic">Container metadata currently unavailable.</p>
                    )}
                </div>
            </div>

            {/* Live Log Console */}
            <div className="bg-white border border-gray-100 rounded-2xl shadow-sm overflow-hidden">
                {/* Console Header / Filters */}
                <div className="p-4 bg-gray-50 border-b border-gray-100 flex flex-col md:flex-row md:items-center justify-between gap-4">
                    <h2 className="text-lg font-bold text-gray-900 flex items-center gap-2">
                        <Terminal className="w-5 h-5 text-gray-600" />
                        Live Application Log Console
                    </h2>
                    
                    <div className="flex flex-wrap items-center gap-3">
                        {/* Search Query */}
                        <div className="relative">
                            <Search className="w-4 h-4 text-gray-400 absolute left-3 top-1/2 -translate-y-1/2" />
                            <input
                                type="text"
                                placeholder="Search logs..."
                                value={searchQuery}
                                onChange={(e) => setSearchQuery(e.target.value)}
                                className="pl-9 pr-3 py-1.5 text-sm rounded-xl border border-gray-200 focus:outline-none focus:border-primary-500 w-48 md:w-56 transition-all bg-white"
                            />
                        </div>

                        {/* Log Level Select */}
                        <select
                            value={filterLevel}
                            onChange={(e) => setFilterLevel(e.target.value)}
                            className="text-sm rounded-xl border border-gray-200 px-3 py-1.5 focus:outline-none focus:border-primary-500 bg-white"
                        >
                            <option value="">All Log Levels</option>
                            <option value="INFO">INFO Only</option>
                            <option value="WARNING">WARNING Only</option>
                            <option value="ERROR">ERROR Only</option>
                        </select>
                    </div>
                </div>

                {/* Console Box */}
                <div className="p-5 bg-gray-900 font-mono text-xs overflow-y-auto max-h-96 min-h-[16rem] flex flex-col gap-1.5 shadow-inner">
                    {filteredLogs.length > 0 ? (
                        filteredLogs.map((log, index) => (
                            <div key={index} className={getLogColor(log)}>
                                {log}
                            </div>
                        ))
                    ) : (
                        <div className="text-gray-500 text-center py-12">
                            No logs found matching your filter options.
                        </div>
                    )}
                    <div ref={logEndRef} />
                </div>
            </div>
        </div>
    );
};

export default Monitoring;
