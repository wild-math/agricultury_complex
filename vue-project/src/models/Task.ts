export interface Task {
  id: string;
  greenhouseName: string;
  type: 'watering' | 'fertilizing';
  dueDate: string; // ISO date string
  weekday: string;
  completed: boolean;
  overdue: boolean;
  brigadir: string;
}
