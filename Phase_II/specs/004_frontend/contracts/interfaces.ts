// specs/004_frontend/contracts/interfaces.ts

/**
 * Interface for a Task as consumed by the frontend.
 * Matches the API's Task schema.
 */
export interface Task {
  id: string;
  user_id: string;
  title: string;
  description?: string;
  completed: boolean;
  created_at: string;
  updated_at: string;
}

/**
 * Interface for a new Task to be created.
 */
export interface TaskCreate {
  title: string;
  description?: string;
}

/**
 * Interface for a User as consumed by the frontend.
 */
export interface User {
  id: string;
  username: string;
  email: string;
}

/**
 * Props for a TaskList component.
 */
export interface TaskListProps {
  tasks: Task[];
  onTaskClick: (taskId: string) => void;
  onTaskToggleComplete: (taskId: string, completed: boolean) => void;
  onTaskDelete: (taskId: string) => void;
}

// Add more interfaces as needed for components, services, etc.
