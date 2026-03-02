import React from 'react';
import { IoBulbOutline } from 'react-icons/io5';

const AnalyticsView = () => {
    return (
        <div>
            <div className="analytics-header">
                <h2>Mental Health Insights</h2>
                <p style={{ color: '#666', fontSize: '0.9em' }}>Analysis based on your conversation history.</p>
            </div>

            {/* 1. Descriptive Summary */}
            <div className="summary-card"
                style={{
                    background: '#e3f2fd',
                    padding: '15px',
                    borderRadius: '10px',
                    marginBottom: '20px',
                    borderLeft: '5px solid #2196f3'
                }}
            >
                <h4 style={{ marginTop: 0, color: '#1565c0', display: 'flex', alignItems: 'center', gap: '8px' }}>
                    <IoBulbOutline size={20} /> AI Summary
                </h4>
                <p id="analytics-summary-text" style={{ color: '#333', lineHeight: 1.5 }}>
                    Loading analysis...
                </p>
            </div>

            {/* 2. Charts Grid */}
            <div className="charts-grid"
                style={{
                    display: 'grid',
                    gridTemplateColumns: '1fr 1fr',
                    gap: '20px',
                    marginBottom: '20px'
                }}
            >
                <div className="chart-card"
                    style={{
                        background: 'white',
                        padding: '15px',
                        borderRadius: '10px',
                        boxShadow: '0 2px 5px rgba(0,0,0,0.05)'
                    }}
                >
                    <h4 style={{ textAlign: 'center', color: '#444' }}>Emotional State Distribution</h4>
                    <div style={{ height: '200px', position: 'relative', background: '#f8f9fa', borderRadius: '8px' }}>
                        {/* Placeholder for State Chart */}
                    </div>
                </div>
                <div className="chart-card"
                    style={{
                        background: 'white',
                        padding: '15px',
                        borderRadius: '10px',
                        boxShadow: '0 2px 5px rgba(0,0,0,0.05)'
                    }}
                >
                    <h4 style={{ textAlign: 'center', color: '#444' }}>Risk Profile</h4>
                    <div style={{ height: '200px', position: 'relative', background: '#f8f9fa', borderRadius: '8px' }}>
                        {/* Placeholder for Risk Chart */}
                    </div>
                </div>
            </div>

            {/* 3. Timeline */}
            <div className="chart-card full-width"
                style={{
                    background: 'white',
                    padding: '15px',
                    borderRadius: '10px',
                    boxShadow: '0 2px 5px rgba(0,0,0,0.05)'
                }}
            >
                <h4 style={{ textAlign: 'center', color: '#444' }}>Mood Timeline (Last 20 Interactions)</h4>
                <div style={{ height: '250px', position: 'relative', background: '#f8f9fa', borderRadius: '8px' }}>
                    {/* Placeholder for Timeline Chart */}
                </div>
            </div>
        </div>
    );
};

export default AnalyticsView;
