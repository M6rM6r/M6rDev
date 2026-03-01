/**
 * M6r System - Type Contracts
 * Rigid definition of global system state.
 */

export interface SystemState {
    theme: 'dark' | 'light';
    auth: boolean;
    aiActive: boolean;
    systemStatus: 'nominal' | 'degraded' | 'critical';
    lastUpdate: number;
}

export interface User {
    id: number;
    username: string;
    is_admin: boolean;
}

export interface AIConsultRequest {
    query: string;
    context?: string;
}

export interface APIResponse<T> {
    status: 'success' | 'error';
    data?: T;
    message?: string;
    error?: any;
}
