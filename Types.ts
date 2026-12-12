export interface ExternalData {
sourceName: string;
sourceType: 'api' | 'database' | 'document';
content: string;
metadata?: Record<string, any>;
}