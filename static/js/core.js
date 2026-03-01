/**
 * M6r Core JS Architecture
 * Predictable, state-driven UI system.
 */

class M6rStore {
    constructor(initialState) {
        this.state = initialState;
        this.listeners = [];
    }

    dispatch(action) {
        const newState = typeof action === 'function' ? action(this.state) : { ...this.state, ...action };
        this.state = newState;
        this.notify();
    }

    subscribe(listener) {
        this.listeners.push(listener);
        return () => {
            this.listeners = this.listeners.filter(l => l !== listener);
        };
    }

    notify() {
        this.listeners.forEach(listener => listener(this.state));
    }
}

const Store = new M6rStore({
    theme: 'dark',
    auth: false,
    aiActive: false,
    systemStatus: 'nominal'
});

// UI Integration
const M6rUI = {
    init() {
        this.bindEvents();
        this.subscribeToStore();
        console.log('[ M6R SYSTEM INITIALIZED ]');
    },

    bindEvents() {
        // AI Integration
        const aiTrigger = document.querySelector('.ai-consult-trigger');
        if (aiTrigger) {
            aiTrigger.addEventListener('click', () => this.handleAIConsult());
        }
    },

    subscribeToStore() {
        Store.subscribe((state) => {
            this.render(state);
        });
    },

    async handleAIConsult() {
        const query = prompt('Enter your technical query:');
        if (!query) return;

        Store.dispatch({ aiActive: true });
        try {
            const response = await fetch('/api/v1/ai/consult', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ query })
            });
            const data = await response.json();
            alert(`AI Response: ${data.response}`);
        } catch (error) {
            console.error('AI Integration Failed:', error);
        } finally {
            Store.dispatch({ aiActive: false });
        }
    },

    render(state) {
        // Selective UI updates based on state
        document.body.classList.toggle('ai-busy', state.aiActive);
        const statusEl = document.querySelector('.system-status');
        if (statusEl) {
            statusEl.textContent = state.systemStatus.toUpperCase();
        }
    }
};

document.addEventListener('DOMContentLoaded', () => M6rUI.init());
