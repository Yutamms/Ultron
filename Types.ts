export type ExecutionMode = 'autonomous' | 'approval' | 'manual';

export type IntentType = 'communication' | 'content_generation' | 'task_automation';

export interface ActionPayload {
  id: string;
  intent: IntentType;
  preferredMode: ExecutionMode;
  payload: Record<string, any>;
  status: 'pending_approval' | 'approved' | 'manual_override';
}
