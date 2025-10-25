/**
 * Hospital Resource Optimization System - Main JavaScript
 */

// Global API base URL
const API_BASE = window.location.origin;

// Utility functions
const utils = {
    formatDate: (date) => new Date(date).toLocaleDateString(),
    formatTime: (date) => new Date(date).toLocaleTimeString(),
    showNotification: (message, type = 'success') => {
        const notification = document.createElement('div');
        notification.className = `notification ${type}`;
        notification.textContent = message;
        document.body.appendChild(notification);

        setTimeout(() => {
            notification.remove();
        }, 3000);
    }
};

// API helper functions
async function apiCall(endpoint, options = {}) {
    try {
        const response = await fetch(`${API_BASE}${endpoint}`, {
            ...options,
            headers: {
                'Content-Type': 'application/json',
                ...options.headers
            }
        });

        if (!response.ok) {
            throw new Error(`HTTP ${response.status}: ${response.statusText}`);
        }

        return await response.json();
    } catch (error) {
        console.error('API call failed:', error);
        throw error;
    }
}

// Load resources
async function loadResources() {
    try {
        const data = await apiCall('/api/resources');
        return data;
    } catch (error) {
        utils.showNotification('Failed to load resources', 'error');
        return null;
    }
}

// Load patients
async function loadPatients() {
    try {
        const data = await apiCall('/api/patients');
        return data;
    } catch (error) {
        utils.showNotification('Failed to load patients', 'error');
        return null;
    }
}

// Load statistics
async function loadStatistics() {
    try {
        const data = await apiCall('/api/stats');
        return data;
    } catch (error) {
        console.error('Failed to load statistics:', error);
        return null;
    }
}

// Initialize dashboard on load
document.addEventListener('DOMContentLoaded', function () {
    initializeDashboard();
});

function initializeDashboard() {
    console.log('Hospital Resource Optimization System initialized');

    // Add smooth scrolling
    document.querySelectorAll('a[href^="#"]').forEach(anchor => {
        anchor.addEventListener('click', function (e) {
            e.preventDefault();
            const target = document.querySelector(this.getAttribute('href'));
            if (target) {
                target.scrollIntoView({ behavior: 'smooth' });
            }
        });
    });
}

// Chart helper functions
const ChartHelpers = {
    createLineChart: (elementId, data, options = {}) => {
        const defaultOptions = {
            responsive: true,
            maintainAspectRatio: false,
            scales: {
                y: { beginAtZero: true }
            }
        };

        return new Chart(document.getElementById(elementId), {
            type: 'line',
            data: data,
            options: { ...defaultOptions, ...options }
        });
    },

    createBarChart: (elementId, data, options = {}) => {
        const defaultOptions = {
            responsive: true,
            maintainAspectRatio: false
        };

        return new Chart(document.getElementById(elementId), {
            type: 'bar',
            data: data,
            options: { ...defaultOptions, ...options }
        });
    },

    createPieChart: (elementId, data, options = {}) => {
        const defaultOptions = {
            responsive: true,
            maintainAspectRatio: false
        };

        return new Chart(document.getElementById(elementId), {
            type: 'pie',
            data: data,
            options: { ...defaultOptions, ...options }
        });
    }
};

// Export for use in other scripts
window.HospitalOptimization = {
    utils,
    apiCall,
    loadResources,
    loadPatients,
    loadStatistics,
    ChartHelpers
};

